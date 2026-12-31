# Git Helper

Git 변경 사항(`git status`, `git diff`)을 읽어 AI로 커밋 메시지와 PR(Pull Request) 초안을 만들어 주는 Python CLI(Command-Line Interface) 도구입니다.

## 요구 환경

- Python 3.10 이상 (추가로 설치할 라이브러리 없음)
- Git

## 설치

```bash
git clone https://github.com/papawolf42/Codyssey-B3-2-Git-Helper.git
cd Codyssey-B3-2-Git-Helper
cp .env.example .env
```

## API 키 설정

`.env`를 열어 사용할 AI의 키를 적습니다. 하나만 적어도 됩니다.

| AI | 필요한 값 | 기본 모델 |
|---|---|---|
| DeepSeek | `DEEPSEEK_API_KEY` | `deepseek-flash` |
| 로컬 AI | `LOCAL_LLM_URL`, `LOCAL_LLM_MODEL` | 없음 |
| Gemini | `GEMINI_API_KEY` | `gemini-3.5-flash-lite` |
| OpenAI | `OPENAI_API_KEY` | `gpt-6-luna` |

## 사용법

Git 저장소 안에서, **커밋하기 전에** 실행합니다.

```bash
python main.py commit   # 커밋 메시지 생성
python main.py pr       # PR 제목과 본문 생성
```

| 옵션 | 설명 | 기본값 |
|---|---|---|
| `--model` | 사용할 모델 | `.env`의 모델, 없으면 기본 모델 |
| `--temperature` | 낮을수록 일정하고 높을수록 다양한 결과 | `0.2` |
| `--max-tokens` | AI 응답의 최대 토큰 수 | `4000` |
| `--safe-mode` | API 키, 이메일 등을 가리고 전송 | 꺼짐 |

## 출력 예시

### 커밋 메시지

```text
$ python main.py commit
[INFO] Git status 수집 완료: 3개 파일 변경 감지
[INFO] Git diff 수집 완료: 83줄
[INFO] AI API 요청 중...
[DONE] 커밋 메시지 생성 완료

--- Commit Message ---
feat: PR 초안 생성 기능 추가

- PR 프롬프트와 검증 로직 추가
- pr 명령 실행 시 PR 초안을 생성해 출력
----------------------
```

### PR 초안

```text
$ python main.py pr --safe-mode
[INFO] 안전 모드: 민감정보 0건을 가렸습니다.
[INFO] Git status 수집 완료: 3개 파일 변경 감지
[INFO] Git diff 수집 완료: 83줄
[INFO] AI API 요청 중...
[DONE] PR 초안 생성 완료

--- PR Title ---
feat: PR 초안 생성 기능 추가

--- PR Body ---
## Why
- `pr` 명령이 `pass`로 비어 있어 PR 초안을 생성할 수 없었음

## What
- PR 초안 생성용 `PR_PROMPT` 추가
- `generate_pr_message` 메서드 추가 (변경 사항 수집 → LLM 호출 → 검증 → 출력)
- 변경 사항이 없으면 안내 메시지를 출력하고 종료
- `main.py`의 `pr` 명령을 `generate_pr_message`에 연결

## How to Test
- `pr` 명령을 실행해 PR 초안이 정상 출력되는지 확인
- 변경 사항이 없는 상태에서 `pr` 명령 실행 시 안내 메시지가 출력되는지 확인
---------------
```

## 주의사항

### 보안

- 변경한 코드가 AI 서버로 전송됩니다. 민감한 내용이 있으면 `--safe-mode`를 사용하세요.
- 안전 모드는 API 키, 비밀번호, 이메일을 `[MASKED]`로 바꿉니다. 모두 찾아내지는 못하니, 실행하기 전에 `git diff HEAD`로 직접 확인하세요.

### 비용

- 명령을 한 번 실행하면 AI를 한 번만 호출합니다. 포맷이 맞지 않더라도 다시 호출하지 않고 `[WARN]`으로 알려줍니다.
- 변경이 클수록 비용이 늘어나므로, 작은 단위로 나눠 실행하는 것을 권장합니다.

### 결과 검토

- AI가 틀린 내용을 쓸 수 있으니 읽어보고 사용하세요.
- AI가 PR 제목이나 섹션 내용을 빠뜨리면 그 자리에 `(작성 필요)`라고 표시됩니다. 직접 채워주세요.
