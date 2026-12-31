URL = (
    "https://generativelanguage.googleapis.com"
    "/v1beta/openai/chat/completions"
)


def get_config(env):
    if env.get("GEMINI_API_KEY"):
        return {
            "url": URL,
            "key": env["GEMINI_API_KEY"],
            "model": env.get("GEMINI_MODEL") or "gemini-3.5-flash-lite",
        }
    return None
