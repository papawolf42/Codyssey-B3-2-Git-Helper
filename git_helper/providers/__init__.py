from git_helper.providers import deepseek, gemini, local, openai

PROVIDERS = {
    "deepseek": deepseek,
    "local": local,
    "gemini": gemini,
    "openai": openai,
}


def get_provider(env):
    for module in PROVIDERS.values():
        config = module.get_config(env)
        if config:
            return config
    raise ValueError("사용 가능한 API 키 또는 로컬 LLM 주소가 없습니다.")
