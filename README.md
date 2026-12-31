# Git Helper

Git 변경 사항(`git status`, `git diff`)을 읽어 AI로 커밋 메시지와 PR(Pull Request) 초안을 만들어 주는 Python CLI(Command-Line Interface) 도구입니다.

## 요구 환경

- Python 3.10 이상 (추가로 설치할 라이브러리 없음)
- Git

## 설치

```bash
git clone <저장소 주소>
cd <내려받은 폴더>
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
