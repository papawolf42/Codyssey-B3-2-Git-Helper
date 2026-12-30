URL = "https://api.openai.com/v1/chat/completions"
MODEL = "gpt-6-luna"


def get_config(env):
    if env.get("OPENAI_API_KEY"):
        return {"url": URL, "key": env["OPENAI_API_KEY"], "model": MODEL}
    return None
