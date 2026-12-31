import http.client
import json
import urllib.error
import urllib.request

from git_helper.providers import get_provider


class LLM:
    def __init__(self, env, args):
        self.provider = get_provider(env)
        self.args = args

    def generate(self, prompt):
        req = self._build_request(prompt)
        try:
            data = self._send_request(req)
        except (
            urllib.error.URLError,
            http.client.HTTPException,
            TimeoutError,
            json.JSONDecodeError,
        ) as err:
            raise self._format_error(err) from None
        return self._extract_message(data)

    def _build_request(self, prompt):
        payload = {
            "model": self.args.model or self.provider["model"],
            "messages": [{"role": "user", "content": prompt}],
            "temperature": self.args.temperature,
            "max_tokens": self.args.max_tokens,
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

    def _extract_message(self, data):
        try:
            message = data["choices"][0]["message"]["content"].strip()
        except (KeyError, IndexError, TypeError, AttributeError):
            raise ValueError("응답에서 메시지를 찾을 수 없습니다.") from None
        if not message:
            raise ValueError("AI가 빈 메시지를 반환했습니다. --max-tokens를 늘려 다시 실행해 주세요.")
        return message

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

    def _format_error(self, err):
        # HTTPError가 URLError의 자식이므로 먼저 검사한다.
        if isinstance(err, urllib.error.HTTPError):
            return ValueError(self._format_http_error(err))
        if isinstance(err, TimeoutError):
            return OSError("요청 시간이 초과되었습니다.")
        if isinstance(err, urllib.error.URLError):
            return OSError(f"네트워크 오류: {err.reason}")
        if isinstance(err, http.client.HTTPException):
            return OSError(f"네트워크 오류: {err}")
        if isinstance(err, json.JSONDecodeError):
            return ValueError("응답을 JSON으로 해석할 수 없습니다.")
        return err
