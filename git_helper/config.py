import os
from pathlib import Path

REQUIRED_KEYS = [
    "OPENAI_API_KEY",
    "GEMINI_API_KEY",
    "DEEPSEEK_API_KEY",
    "LOCAL_LLM_URL",
]


def _read_dotenv():
    env = {}
    env_path = Path(".env")
    if not env_path.exists():
        return env

    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        env[name.strip()] = value.strip().strip('"').strip("'").strip()
    return env


def _check_required_keys(env):
    found = False
    for key in REQUIRED_KEYS:
        if env.get(key, "").strip():
            found = True
            break
    if not found:
        names = ", ".join(REQUIRED_KEYS)
        raise ValueError(
            f"{names} 환경변수가 설정되지 않았습니다.\n"
            '## 예) export GEMINI_API_KEY="YOUR_KEY"'
        )


def load_env():
    env = _read_dotenv()
    for name, value in os.environ.items():
        if value.strip():
            env[name] = value.strip()
    _check_required_keys(env)
    return env
