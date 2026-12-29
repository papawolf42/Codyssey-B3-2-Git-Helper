import json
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
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"].strip()
