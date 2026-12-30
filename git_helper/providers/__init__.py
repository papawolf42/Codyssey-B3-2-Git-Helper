from git_helper.providers import deepseek, gemini

PROVIDERS = {
    "deepseek": deepseek,
    "gemini": gemini,
}


def get_provider(env):
    for module in PROVIDERS.values():
        config = module.get_config(env)
        if config:
            return config
    raise ValueError("사용 가능한 API 키가 없습니다.")
