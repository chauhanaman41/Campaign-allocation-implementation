"""List accessible Flash models without generating content."""
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from credentials import google_api_key

def main():
    request = Request('https://generativelanguage.googleapis.com/v1beta/models', headers={'x-goog-api-key': google_api_key()})
    try:
        with urlopen(request, timeout=30) as response:
            data = json.load(response)
        names = [m['name'] for m in data.get('models', []) if 'flash' in m['name'].lower() and 'generateContent' in m.get('supportedGenerationMethods', [])]
        print(json.dumps(names, indent=2))
        return 0
    except HTTPError as error:
        # Surface provider validation details without reflecting the credential.
        body = error.read().decode('utf-8', errors='replace')
        try:
            message = json.loads(body).get('error', {}).get('message', '')
        except ValueError:
            message = ''
        message = message.replace(google_api_key(), '[redacted]')
        print('Model listing returned HTTP', error.code, message[:400])
        return 1
    except URLError:
        print('Model listing unavailable due to network access')
        return 2

if __name__ == '__main__':
    raise SystemExit(main())
