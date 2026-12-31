import subprocess

from git_helper.safe_mode import mask_secrets


def run_git(args):
    result = subprocess.run(
        ["git"] + args,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode != 0:
        raise ValueError(result.stderr.strip())
    return result.stdout


def git_status():
    return run_git(["status", "--porcelain"])


@mask_secrets
def git_diff():
    return run_git(["diff", "HEAD"])
