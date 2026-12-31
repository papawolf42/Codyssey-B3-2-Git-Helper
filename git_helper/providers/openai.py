URL = "https://api.openai.com/v1/chat/completions"


def get_config(env):
    if env.get("OPENAI_API_KEY"):
        return {
            "url": URL,
            "key": env["OPENAI_API_KEY"],
            "model": env.get("OPENAI_MODEL") or "gpt-6-luna",
        }
    return None
