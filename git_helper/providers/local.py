def get_config(env):
    if env.get("LOCAL_LLM_URL"):
        return {
            "url": env["LOCAL_LLM_URL"],
            "key": env.get("LOCAL_LLM_API_KEY", ""),
            "model": env.get("LOCAL_LLM_MODEL", ""),
        }
    return None
