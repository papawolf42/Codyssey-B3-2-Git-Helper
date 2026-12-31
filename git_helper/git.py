import subprocess


def run_git(args):
    result = subprocess.run(
        ["git"] + args,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if result.returncode != 0:
        raise ValueError(result.stderr.strip())
    return result.stdout


def git_status():
    return run_git(["status", "--porcelain"])


def git_diff():
    return run_git(["diff", "HEAD"])
