COMMIT_TITLE_RECOMMENDED = 50
COMMIT_TITLE_MAX = 72
PR_TITLE_MAX = 80


def validate_commit_message(message):
    title, lines = _find_title(message)
    if not title:
        return message, ["커밋 제목을 찾지 못해 AI 응답을 그대로 출력합니다."]

    warnings = []
    if len(title) > COMMIT_TITLE_MAX:
        title = _cut_title(title, COMMIT_TITLE_MAX)
        warnings.append(f"커밋 제목이 {COMMIT_TITLE_MAX}자를 넘어 잘랐습니다.")
    elif len(title) > COMMIT_TITLE_RECOMMENDED:
        warnings.append(f"커밋 제목이 권장 {COMMIT_TITLE_RECOMMENDED}자를 넘었습니다.")

    bullets = [line for line in lines if line.startswith("- ")]
    if not bullets:
        warnings.append("커밋 본문에서 '- ' 불릿을 찾지 못했습니다.")
        return title, warnings
    return title + "\n\n" + "\n".join(bullets), warnings


def validate_pr_message(message):
    title, lines = _find_title(message)
    if not title:
        return "(작성 필요)", message, ["PR 제목을 찾지 못해 AI 응답을 그대로 출력합니다."]

    warnings = []
    if len(title) > PR_TITLE_MAX:
        title = _cut_title(title, PR_TITLE_MAX)
        warnings.append(f"PR 제목이 {PR_TITLE_MAX}자를 넘어 잘랐습니다.")

    body = [line for line in lines if line.startswith(("## ", "- "))]
    for section in ("## Why", "## What", "## How to Test"):
        if section not in body:
            body.append(section)
        below = body.index(section) + 1
        if below == len(body) or body[below].startswith("## "):
            body.insert(below, "- (작성 필요)")
            warnings.append(f"PR 본문의 '{section}'에서 불릿을 찾지 못했습니다.")
    return title, "\n".join(body).replace("\n## ", "\n\n## "), warnings


def _find_title(message):
    lines = [line.strip() for line in message.splitlines()]
    for index, line in enumerate(lines):
        if line.startswith(("feat: ", "fix: ", "refactor: ", "docs: ", "chore: ")):
            return line, lines[index + 1 :]
    return "", lines


def _cut_title(title, limit):
    # 단어 중간이 아니라 띄어쓰기에서 자르되, 너무 짧아지면 최대 길이에서 자른다.
    cut = title[: limit + 1].rpartition(" ")[0].rstrip()
    if len(cut) > COMMIT_TITLE_RECOMMENDED:
        return cut
    return title[:limit]
