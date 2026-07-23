# OpenAI Streamlit 챗봇

`gpt-4o-mini`를 사용하는 간단한 스트리밍 챗봇입니다.

## 로컬 실행

1. 가상환경을 만든 뒤 의존성을 설치합니다.

   ```bash
   pip install -r requirements.txt
   ```

2. `.streamlit/secrets.toml.example`을 복사해 `.streamlit/secrets.toml`로 만들고 API 키를 입력합니다.

   ```toml
   OPENAI_API_KEY = "sk-..."
   ```

3. 앱을 실행합니다.

   ```bash
   streamlit run app.py
   ```

## Streamlit Community Cloud 배포

1. 이 폴더를 GitHub 저장소에 올립니다.
2. Streamlit Community Cloud에서 해당 저장소를 선택하고, 메인 파일에 `app.py`를 지정합니다.
3. 앱의 **Settings → Secrets**에 다음을 저장합니다.

   ```toml
   OPENAI_API_KEY = "sk-..."
   ```

API 키는 저장소나 코드에 포함하지 마세요.
