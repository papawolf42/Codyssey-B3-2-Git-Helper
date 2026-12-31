import sys

from git_helper.config import load_env
from git_helper.formatter import (
    format_commit_message,
    print_changes_info,
    print_commit_message,
)
from git_helper.git import git_diff, git_status
from git_helper.llm import LLM

COMMIT_PROMPT = (
    "다음 Git 변경 사항을 요약해 커밋 메시지 1개를 한국어로 작성하세요.\n\n"
    "출력 형식:\n"
    "type: 핵심 요약\n\n"
    "- 핵심 변경\n\n"
    "규칙:\n"
    "- type은 feat(기능 추가), fix(버그 수정), refactor(동작 변화 없는 구조 개선), "
    "docs(문서), chore(기타) 중 하나\n"
    "- 제목은 50자 이내, 불릿은 1~3개\n"
    "- 변경 사항에 없는 내용은 추측해서 쓰지 않기\n"
    "- 설명이나 코드 블록 없이 커밋 메시지만 출력\n\n"
)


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

        diff_result = git_diff()
        print_changes_info(result.stdout, diff_result.stdout)
        print("[INFO] AI API 요청 중...")

        prompt = (
            COMMIT_PROMPT
            + f"[git status]\n{result.stdout}\n"
            + f"[git diff]\n{diff_result.stdout}"
        )
        message = self.llm.generate(prompt)
        message, warnings = format_commit_message(message)
        print_commit_message(message, warnings)
        return 0
