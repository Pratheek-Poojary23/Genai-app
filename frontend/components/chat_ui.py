
import streamlit as st

from services.api_client import send_message


def render_chat():

    st.title("GenAI Local Assistant")
    st.caption("Powered by Qwen3:4B and Ollama")

    # Initialize conversation history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display previous conversation
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User input
    user_input = st.chat_input("Ask me anything...")

    if user_input:

        # Save and display user message
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.markdown(user_input)

        # Generate assistant response
        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                try:
                    ai_response = send_message(user_input)

                    st.markdown(ai_response)

                    # Save assistant response
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": ai_response
                    })

                except RuntimeError as exc:

                    st.error(str(exc))
