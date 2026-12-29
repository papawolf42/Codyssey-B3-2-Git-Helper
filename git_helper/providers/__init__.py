from git_helper.providers import gemini


def get_provider(env):
    config = gemini.get_config(env)
    if config:
        return config
    raise ValueError("사용 가능한 API 키가 없습니다.")
