import json
import urllib.error
import urllib.request

from git_helper.providers import get_provider


class LLM:
    def __init__(self, env):
        self.provider = get_provider(env)

    def generate(self, prompt):
        payload = {
            "model": self.provider["model"],
            "messages": [{"role": "user", "content": prompt}],
        }
        headers = {"Content-Type": "application/json"}
        if self.provider["key"]:
            headers["Authorization"] = f"Bearer {self.provider['key']}"
        req = urllib.request.Request(
            self.provider["url"],
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            raise ValueError(
                f"AI API 오류 ({err.code}): {err.reason}"
            ) from None
        except urllib.error.URLError as err:
            raise OSError(f"AI API 네트워크 오류: {err.reason}") from None
        return data["choices"][0]["message"]["content"].strip()
