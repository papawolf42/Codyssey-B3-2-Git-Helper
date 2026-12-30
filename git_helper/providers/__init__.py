from git_helper.providers import deepseek, gemini, local, openai

PROVIDERS = {
    "deepseek": deepseek,
    "local": local,
    "gemini": gemini,
    "openai": openai,
}


def get_provider(env):
    raw = env.get("LLM_PRIORITY", "")
    names = raw.split(",") if raw else PROVIDERS.keys()
    for name in names:
        module = PROVIDERS.get(name.strip().lower())
        config = module.get_config(env) if module else None
        if config:
            return config
    raise ValueError("사용 가능한 API 키 또는 로컬 LLM 주소가 없습니다.")
