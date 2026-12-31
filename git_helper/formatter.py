COMMIT_TITLE_RECOMMENDED = 50
COMMIT_TITLE_MAX = 72


def print_changes_info(status_text, diff_text):
    file_count = len(status_text.splitlines())
    diff_lines = len(diff_text.splitlines())
    print(f"[INFO] Git status 수집 완료: {file_count}개 파일 변경 감지")
    print(f"[INFO] Git diff 수집 완료: {diff_lines}줄")


def format_commit_message(message):
    title, bullets = "", []
    for line in message.splitlines():
        line = line.strip()
        is_title = line.startswith(("feat: ", "fix: ", "refactor: ", "docs: ", "chore: "))
        if is_title and not title:
            title = line
        elif title and line.startswith("- "):
            bullets.append(line)
    if not title:
        return message, ["커밋 제목을 찾지 못해 AI 응답을 그대로 출력합니다."]

    warnings = []
    if len(title) > COMMIT_TITLE_MAX:
        title = _cut_title(title)
        warnings.append(f"커밋 제목이 {COMMIT_TITLE_MAX}자를 넘어 잘랐습니다.")
    elif len(title) > COMMIT_TITLE_RECOMMENDED:
        warnings.append(f"커밋 제목이 권장 {COMMIT_TITLE_RECOMMENDED}자를 넘었습니다.")
    if not bullets:
        warnings.append("커밋 본문에서 '- ' 불릿을 찾지 못했습니다.")
        return title, warnings
    return title + "\n\n" + "\n".join(bullets), warnings


def print_commit_message(message, warnings):
    for warning in warnings:
        print(f"[WARN] {warning}")
    print("[DONE] 커밋 메시지 생성 완료")
    print(f"\n--- Commit Message ---\n{message}\n----------------------")


def _cut_title(title):
    # 단어 중간이 아니라 띄어쓰기에서 자르되, 너무 짧아지면 최대 길이에서 자른다.
    cut = title[: COMMIT_TITLE_MAX + 1].rpartition(" ")[0].rstrip()
    if len(cut) > COMMIT_TITLE_RECOMMENDED:
        return cut
    return title[:COMMIT_TITLE_MAX]
