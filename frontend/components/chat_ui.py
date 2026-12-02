
import streamlit as st

from services.api_client import send_message


def render_chat():

    st.title("GenAI Local Assistant")

    st.caption("Powered by Qwen3:4B and Ollama")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_input = st.chat_input("Ask me anything...")

    if user_input:

        # Save the current user message
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        # Previous messages, excluding the latest user message
        history = st.session_state.messages[:-1]

        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                try:
                    ai_response = send_message(
                        user_input,
                        history
                    )

                    st.markdown(ai_response)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": ai_response
                    })

                except RuntimeError as exc:
                    st.error(str(exc))
