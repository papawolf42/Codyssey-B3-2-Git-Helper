import functools
import re

MASK_RULES = [
    # 코드 속 문자열: api_key = "...", "password": "..."
    (
        r"""((?i:api_?key|token|secret|password)\w*["']?\s*[:=]\s*["'])[^"'\n]+""",
        r"\1[MASKED]",
    ),
    # .env 형식: OPENAI_API_KEY=...
    (r"""((?:KEY|TOKEN|SECRET|PASSWORD)=)[^\s"']+""", r"\1[MASKED]"),
    # API 키 모양: OpenAI·DeepSeek(sk-), Gemini(AIza, AQ.)
    (r"\b(?:sk-|AIza|AQ\.)[\w-]{20,}", "[MASKED]"),
    # 이메일
    (r"\w[\w.+-]*@[\w.-]+\.[A-Za-z]{2,}", "[MASKED]"),
]


def mask_secrets(func):
    @functools.wraps(func)
    def wrapper(safe_mode):
        text = func()
        if not safe_mode:
            return text

        total = 0
        for pattern, replacement in MASK_RULES:
            text, count = re.subn(pattern, replacement, text)
            total += count
        print(f"[INFO] 안전 모드: 민감정보 {total}건을 가렸습니다.")
        return text

    return wrapper
