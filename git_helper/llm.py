import json
import urllib.error
import urllib.request

from git_helper.providers import get_provider


class LLM:
    def __init__(self, env):
        self.provider = get_provider(env)

    def generate(self, prompt):
        req = self._build_request(prompt)
        try:
            data = self._send_request(req)
        except urllib.error.HTTPError as err:
            raise ValueError(self._format_http_error(err)) from None
        except urllib.error.URLError as err:
            raise OSError(f"AI API 네트워크 오류: {err.reason}") from None
        return data["choices"][0]["message"]["content"].strip()

    def _build_request(self, prompt):
        payload = {
            "model": self.provider["model"],
            "messages": [{"role": "user", "content": prompt}],
        }
        headers = {"Content-Type": "application/json"}
        if self.provider["key"]:
            headers["Authorization"] = f"Bearer {self.provider['key']}"
        return urllib.request.Request(
            self.provider["url"],
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )

    def _send_request(self, req):
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))

    # 상태 코드 레퍼런스: https://developer.mozilla.org/ko/docs/Web/HTTP/Reference/Status
    def _format_http_error(self, err):
        detail = ""
        try:
            body = json.loads(err.read().decode("utf-8", errors="replace"))
            if isinstance(body, list) and body:
                body = body[0]
            detail = body["error"]["message"].strip()
        except (ValueError, KeyError, TypeError, AttributeError):
            pass
        if detail:
            return f"{err.code} {err.reason}: {detail}"
        return f"{err.code} {err.reason}"
