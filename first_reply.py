"""Ask one public question using the Python 3 standard library."""
import json
import os
import sys
import urllib.error
import urllib.request
from urllib.parse import unquote

URL = "https://api.saylek.com/v1/chat/completions"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def ask(key, model):
    request = urllib.request.Request(
        URL,
        data=json.dumps({
            "model": model,
            "messages": [{"role": "user", "content": "What is a GPU? Answer in one sentence."}],
        }).encode(),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    with urllib.request.build_opener(NoRedirect).open(request, timeout=180) as response:
        answer = json.load(response)["choices"][0]["message"]["content"]
        served = response.headers.get("X-Saylek-Served-Model")
        if not isinstance(answer, str) or not answer.strip():
            raise ValueError("No text")
        return {"answer": answer, "served_model": unquote(served) if served else None}


if __name__ == "__main__":
    key, model = os.getenv("SAYLEK_API_KEY"), os.getenv("SAYLEK_MODEL")
    if not key or not model:
        sys.exit("Set SAYLEK_API_KEY and SAYLEK_MODEL first.")
    try:
        print(json.dumps(ask(key, model), indent=2))
    except urllib.error.HTTPError as error:
        sys.exit(f"HTTP {error.code}. See Troubleshooting in README.md.")
    except (OSError, ValueError, KeyError, IndexError, TypeError):
        sys.exit("No usable reply. Check connectivity and model availability.")
