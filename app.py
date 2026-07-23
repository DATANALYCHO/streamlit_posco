import streamlit as st
from openai import OpenAI


MODEL = "gpt-4o-mini"
SYSTEM_PROMPT = """You are a helpful, friendly assistant. Reply in the same language as the user when possible."""


st.set_page_config(page_title="OpenAI 챗봇", page_icon="💬", layout="centered")


def get_api_key() -> str | None:
    """Read the key from Streamlit Community Cloud secrets (or local secrets.toml)."""
    try:
        return st.secrets.get("OPENAI_API_KEY")
    except Exception:
        return None


api_key = get_api_key()

st.title("💬 OpenAI 챗봇")
st.caption(f"모델: `{MODEL}`")

with st.sidebar:
    st.header("설정")
    st.write("API 키는 Streamlit Secrets에서 안전하게 관리됩니다.")
    if st.button("대화 지우기", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

if not api_key:
    st.error("`OPENAI_API_KEY` Secret이 설정되지 않았습니다.")
    st.info(
        "Streamlit Community Cloud에서 앱의 Settings → Secrets에 다음을 추가하세요:\n\n"
        '```toml\nOPENAI_API_KEY = "sk-..."\n```'
    )
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.chat_input("메시지를 입력하세요"):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            client = OpenAI(api_key=api_key)
            stream = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    *st.session_state.messages,
                ],
                stream=True,
            )
            response = st.write_stream(
                chunk.choices[0].delta.content or "" for chunk in stream
            )
            st.session_state.messages.append(
                {"role": "assistant", "content": response}
            )
        except Exception as error:
            st.error("응답을 생성하지 못했습니다. API 키와 사용 한도를 확인해 주세요.")
            st.caption(f"오류 정보: {error}")
