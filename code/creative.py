"""Provenance-bound inspection input; decisions never derive from filenames."""
import hashlib
import json
from pathlib import Path
from inspection_validation import validate

class CreativeIndex:
    def __init__(self, path=None):
        self.entries = json.loads(Path(path).read_text(encoding="utf-8")) if path else {}

    def approval(self, request, ad, scope, limit, dataset, segments=()):
        key = request["case_id"] + "/" + scope["scope_id"] + "/" + ad["ad_id"]
        entry = self.entries.get(key)
        if not entry:
            return None
        material = self.material(request, ad, scope, limit, segments)
        digest = hashlib.sha256(json.dumps(material, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        if entry.get("context_sha256") != digest:
            raise ValueError("Stale creative inspection context")
        for asset in ad["media_path"].splitlines():
            path = (Path(dataset) / asset).resolve()
            if not path.is_relative_to(Path(dataset).resolve()):
                raise ValueError("Media path escapes dataset")
            expected = entry.get("asset_hashes", {}).get(asset)
            if expected != hashlib.sha256(path.read_bytes()).hexdigest():
                raise ValueError("Missing or stale creative asset hash")
        if type(entry.get("approved")) is not bool or not entry.get("observations"):
            raise ValueError("Incomplete creative inspection")
        if entry.get("uncertain") and entry["approved"]:
            raise ValueError("Uncertain inspection cannot authorize spend")
        if entry.get("material") != material:
            raise ValueError("Inspection material differs from verified context")
        return validate(entry)

    @staticmethod
    def material(request, ad, scope, limit, segments=()):
        return {"inspection_contract_version": 2,
                "question": request["question"], "as_of": request["as_of"], "ad": ad,
                "scope": scope, "limit": limit,
                "served_segments": sorted(segments, key=lambda s: (s["delivery_id"], s["segment_start_ms"], s["segment_report_id"]))}

    @staticmethod
    def request(request, ad, scope, limit, dataset, segments=()):
        material = CreativeIndex.material(request, ad, scope, limit, segments)
        root = Path(dataset).resolve()
        paths = {a: (root/a).resolve() for a in ad["media_path"].splitlines()}
        if any(not p.is_relative_to(root) for p in paths.values()):
            raise ValueError("Media path escapes dataset")
        return {"key": request["case_id"] + "/" + scope["scope_id"] + "/" + ad["ad_id"],
                "context_sha256": hashlib.sha256(json.dumps(material, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
                "asset_hashes": {a: hashlib.sha256(p.read_bytes()).hexdigest() for a,p in paths.items()},
                "material": material}
