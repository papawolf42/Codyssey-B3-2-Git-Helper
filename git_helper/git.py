import subprocess


def run_git(args):
    return subprocess.run(
        ["git"] + args,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )


def git_status():
    return run_git(["status", "--porcelain"])


def git_diff():
    return run_git(["diff", "HEAD"])
