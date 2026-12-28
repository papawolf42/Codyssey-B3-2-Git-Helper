import sys

from git_helper.config import load_env
from git_helper.git import git_diff, git_status


class GitHelper:
    def __init__(self):
        self.env = load_env()

    def generate_commit_message(self):
        result = git_status()
        if result.returncode != 0:
            print(f"[ERROR] {result.stderr.strip()}", file=sys.stderr)
            return 1
        if not result.stdout:
            print("[INFO] 변경 사항이 없습니다.")
            return 0
        print(result.stdout)

        diff_result = git_diff()
        print(diff_result.stdout)
        return 0
