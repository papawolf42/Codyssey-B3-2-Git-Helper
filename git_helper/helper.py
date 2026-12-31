from git_helper.config import load_env
from git_helper.formatter import (
    print_changes_info,
    print_commit_message,
    print_pr_message,
)
from git_helper.git import git_diff, git_status
from git_helper.llm import LLM
from git_helper.prompts import COMMIT_PROMPT, PR_PROMPT
from git_helper.validator import validate_commit_message, validate_pr_message


class GitHelper:
    def __init__(self, args):
        self.args = args
        self.env = load_env()
        self.llm = LLM(self.env, args)

    def generate_commit_message(self):
        changes = self._collect_changes()
        if not changes:
            print("[INFO] 변경 사항이 없습니다. 커밋 메시지를 생성하지 않고 종료합니다.")
            return 0

        message = self.llm.generate(COMMIT_PROMPT + changes)
        message, warnings = validate_commit_message(message)
        print_commit_message(message, warnings)
        return 0

    def generate_pr_message(self):
        changes = self._collect_changes()
        if not changes:
            print("[INFO] 변경 사항이 없습니다. PR 초안을 생성하지 않고 종료합니다.")
            return 0

        message = self.llm.generate(PR_PROMPT + changes)
        title, body, warnings = validate_pr_message(message)
        print_pr_message(title, body, warnings)
        return 0

    def _collect_changes(self):
        status_text = git_status()
        if not status_text:
            return ""

        diff_text = git_diff(self.args.safe_mode)
        print_changes_info(status_text, diff_text)
        print("[INFO] AI API 요청 중...")
        return f"[git status]\n{status_text}\n[git diff]\n{diff_text}"
