def print_changes_info(status_text, diff_text):
    file_count = len(status_text.splitlines())
    diff_lines = len(diff_text.splitlines())
    print(f"[INFO] Git status 수집 완료: {file_count}개 파일 변경 감지")
    print(f"[INFO] Git diff 수집 완료: {diff_lines}줄")
    if "??" in status_text:
        print("[INFO] 새 파일은 git add를 해야 AI에게 전달됩니다.")


def print_commit_message(message, warnings):
    for warning in warnings:
        print(f"[WARN] {warning}")
    print("[DONE] 커밋 메시지 생성 완료")
    print(f"\n--- Commit Message ---\n{message}\n----------------------")


def print_pr_message(title, body, warnings):
    for warning in warnings:
        print(f"[WARN] {warning}")
    print("[DONE] PR 초안 생성 완료")
    print(f"\n--- PR Title ---\n{title}")
    print(f"\n--- PR Body ---\n{body}\n---------------")
