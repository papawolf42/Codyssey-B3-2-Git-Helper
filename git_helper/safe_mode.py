import functools
import re

MASK_RULES = [
    # 이름 = 값: api_key = "...", OPENAI_API_KEY=..., password: ...
    (r"(apikey|_key|token|secret|password)\W*[:=].+", r"\1 = [MASKED]"),
    # API 키 모양: OpenAI·DeepSeek(sk-), Gemini(AIza, AQ.), GitHub(ghp_), AWS(AKIA)
    (r"\b(sk-|AIza|AQ\.|ghp_|AKIA)[\w-]{16,}", "[MASKED]"),
    # 이메일
    (r"\w[\w.+-]*@[\w.-]+\.\w+", "[MASKED]"),
]


def mask_secrets(func):
    @functools.wraps(func)
    def wrapper(safe_mode):
        text = func()
        if not safe_mode:
            return text

        total = 0
        for pattern, replacement in MASK_RULES:
            text, count = re.subn(pattern, replacement, text, flags=re.IGNORECASE)
            total += count
        print(f"[INFO] 안전 모드: 민감정보 {total}건을 가렸습니다.")
        return text

    return wrapper
