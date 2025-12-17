# Streamlit UI

import streamlit as st

def render_ui(chatbot):
    st.set_page_config(
        page_title="Ford Mustang FAQ Chatbot",
        page_icon="🚗",
        layout="centered"
    )

    st.markdown("""
    <style>
    .user-msg {
        background-color: #0d6efd;
        color: white;
        padding: 10px;
        border-radius: 10px;
        margin-bottom: 8px;
    }
    .bot-msg {
        background-color: #212529;
        color: #f8f9fa;
        padding: 10px;
        border-radius: 10px;
        margin-bottom: 15px;
    }
    </style>
    """, unsafe_allow_html=True)

    st.title("🚗 Ford Mustang FAQ Chatbot")

    if "history" not in st.session_state:
        st.session_state.history = []

    user_input = st.text_input("Ask a question about Ford Mustang")

    if st.button("Send") and user_input:
        response = chatbot.get_response(user_input)
        st.session_state.history.append((user_input, response))

    for user, bot in st.session_state.history:
        st.markdown(f"<div class='user-msg'>You: {user}</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='bot-msg'>Bot: {bot}</div>", unsafe_allow_html=True)
