"""Explicit Gemini calls with token preflight and durable usage records.

No automatic generation retries on ambiguous timeouts: a timeout can still be billed.
HTTP 4xx rejections (such as 429 rate limits) release their unbilled reservation.
"""
import base64
from datetime import datetime, timezone
import hashlib
import json
import mimetypes
from pathlib import Path
import re
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import uuid
from credentials import google_api_key


class ProviderRejectionError(RuntimeError):
    def __init__(self, code, message):
        self.code = code
        super().__init__(message)


class Gemini:
    def __init__(self, model, cache, ledger, input_rate, output_rate, budget,
                 max_output_tokens=8192, thinking_level=None):
        if not re.fullmatch(r"[a-zA-Z0-9.-]+", model):
            raise ValueError("Invalid model identifier")
        if min(input_rate, output_rate) < 0 or budget <= 0 or max_output_tokens <= 0:
            raise ValueError("Invalid model budget or rate")
        self.model = model
        self.cache = Path(cache)
        self.cache.mkdir(parents=True, exist_ok=True)
        self.ledger = Path(ledger)
        self.input_rate, self.output_rate, self.budget = input_rate, output_rate, budget
        self.max_output_tokens = max_output_tokens
        self.thinking_level = thinking_level
        self._key = google_api_key()
        self.last_record = None
        self._refresh_spent()

    def _refresh_spent(self):
        records = [json.loads(s) for s in self.ledger.read_text(encoding="utf-8").splitlines()] if self.ledger.exists() else []
        by_call = {r.get("call_id", str(i)): r for i, r in enumerate(records)}
        self.spent = sum(r.get("cost_usd", r.get("reserved_usd", 0)) for r in by_call.values())

    def _append(self, record):
        self.ledger.parent.mkdir(parents=True, exist_ok=True)
        with self.ledger.open("a", encoding="utf-8", newline="\n") as file:
            file.write(json.dumps(record) + "\n")

    def _post(self, method, body):
        request = Request("https://generativelanguage.googleapis.com/v1beta/models/" + self.model + ":" + method,
                          data=json.dumps(body).encode(),
                          headers={"Content-Type": "application/json", "x-goog-api-key": self._key})
        try:
            with urlopen(request, timeout=240) as response:
                return json.load(response)
        except HTTPError as exc:
            try:
                detail = json.loads(exc.read()).get("error", {}).get("message", "")
            except (ValueError, AttributeError):
                detail = ""
            msg = "Model HTTP error " + str(exc.code) + ": " + detail.replace(self._key, "[redacted]")[:400]
            if exc.code in (400, 403, 404, 429, 503):
                raise ProviderRejectionError(exc.code, msg) from None
            raise RuntimeError(msg) from None
        except (URLError, TimeoutError):
            raise RuntimeError("Model network request failed; generation billing may be unknown") from None

    def call(self, prompt, media=(), response_schema=None):
        parts = [{"text": prompt}]
        hashes = []
        for file in media:
            raw = Path(file).read_bytes()
            hashes.append(hashlib.sha256(raw).hexdigest())
            parts.append({"inlineData": {"mimeType": mimetypes.guess_type(str(file))[0],
                                         "data": base64.b64encode(raw).decode()}})
        config = {"temperature": 0, "responseMimeType": "application/json",
                  "maxOutputTokens": self.max_output_tokens}
        if self.thinking_level:
            config["thinkingConfig"] = {"thinkingLevel": self.thinking_level}
        if response_schema:
            config["responseSchema"] = response_schema
        fingerprint = hashlib.sha256(json.dumps([self.model, prompt, hashes, config]).encode()).hexdigest()
        cached = self.cache / (fingerprint + ".json")
        if cached.exists():
            data = json.loads(cached.read_text(encoding="utf-8"))
            self.last_record = {**data["record"], "cache_hit": True}
            return data["result"]
        contents = [{"role": "user", "parts": parts}]
        body = {"contents": contents, "generationConfig": config}
        if len(json.dumps(body).encode()) > 19_000_000:
            raise ValueError("Combined inline request exceeds 19 MB transport limit")
        token_count = self._post("countTokens", {"contents": contents})["totalTokens"]
        reserve = (token_count * self.input_rate + self.max_output_tokens * self.output_rate) / 1_000_000
        self._refresh_spent()
        if self.spent + reserve > self.budget:
            raise RuntimeError("Configured cumulative model budget would be exceeded")
        record = {"call_id": str(uuid.uuid4()), "at": datetime.now(timezone.utc).isoformat(),
                  "model": self.model, "provider": "Google", "request_hash": fingerprint,
                  "input_rate_per_million": self.input_rate, "output_rate_per_million": self.output_rate,
                  "status": "reserved", "reserved_usd": reserve, "cache_hit": False}
        self._append(record)
        try:
            data = self._post("generateContent", body)
        except ProviderRejectionError as exc:
            record.update(status="rejected_unbilled", cost_usd=0, reserved_usd=0, http_status=exc.code)
            self._append(record)
            self._refresh_spent()
            raise
        usage = data.get("usageMetadata", {})
        if "promptTokenCount" not in usage:
            raise RuntimeError("Provider omitted usage; reservation remains pending")
        inp = usage["promptTokenCount"]
        out = usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0)
        cost = (inp * self.input_rate + out * self.output_rate) / 1_000_000
        record.update(status="completed", input_tokens=inp, output_tokens=out, cost_usd=cost,
                      usage=usage, resolved_model=data.get("modelVersion", self.model))
        self._append(record)
        self.last_record = record
        self._refresh_spent()
        candidate = data.get("candidates", [{}])[0]
        text = "".join(p.get("text", "") for p in candidate.get("content", {}).get("parts", []) if not p.get("thought"))
        if candidate.get("finishReason") != "STOP":
            raise RuntimeError("Incomplete model response")
        result = json.loads(text)
        if not isinstance(result, dict):
            raise ValueError("Model response must be a JSON object")
        cached.write_text(json.dumps({"result": result, "record": record}, ensure_ascii=False), encoding="utf-8")
        return result

