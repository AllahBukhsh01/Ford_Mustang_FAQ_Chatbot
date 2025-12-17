# Entry point

from app.chatbot import FAQChatbot
from app.ui import render_ui

chatbot = FAQChatbot("data/ford_mustang_faqs_large.csv")
render_ui(chatbot)
