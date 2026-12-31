URL = "https://api.deepseek.com/chat/completions"


def get_config(env):
    if env.get("DEEPSEEK_API_KEY"):
        return {
            "url": URL,
            "key": env["DEEPSEEK_API_KEY"],
            "model": env.get("DEEPSEEK_MODEL") or "deepseek-flash",
        }
    return None
