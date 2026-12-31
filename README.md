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
