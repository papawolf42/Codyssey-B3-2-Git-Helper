URL = "https://api.deepseek.com/chat/completions"
MODEL = "deepseek-flash"


def get_config(env):
    if env.get("DEEPSEEK_API_KEY"):
        return {"url": URL, "key": env["DEEPSEEK_API_KEY"], "model": MODEL}
    return None
