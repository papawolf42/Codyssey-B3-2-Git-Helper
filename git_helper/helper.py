import sys

from git_helper.config import load_env
from git_helper.git import git_diff, git_status
from git_helper.llm import LLM

COMMIT_PROMPT = "다음 Git 변경 사항을 보고 커밋 메시지 초안을 작성해 주세요.\n\n"


class GitHelper:
    def __init__(self):
        self.env = load_env()
        self.llm = LLM(self.env)

    def generate_commit_message(self):
        result = git_status()
        if result.returncode != 0:
            print(f"[ERROR] {result.stderr.strip()}", file=sys.stderr)
            return 1
        if not result.stdout:
            print("[INFO] 변경 사항이 없습니다. 커밋 메시지를 생성하지 않고 종료합니다.")
            return 0
        print(result.stdout)

        diff_result = git_diff()
        prompt = COMMIT_PROMPT + f"{result.stdout}\n{diff_result.stdout}"
        print(self.llm.generate(prompt))
        return 0
