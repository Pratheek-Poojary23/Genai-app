
import streamlit as st

from components.chat_ui import render_chat


# Page configuration
st.set_page_config(
    page_title="GenAI Local Assistant",
    page_icon="🤖",
    layout="centered"
)


# Application entry point
def main():

    render_chat()


if __name__ == "__main__":
    main()


# to run : python -m streamlit run app.py