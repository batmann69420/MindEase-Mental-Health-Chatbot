# ui.py
import streamlit as st

def setup_page():
    st.set_page_config(
        page_title=" 🧠MindEase GPT",
        page_icon="💬",
        layout="centered"
    )
    st.markdown("""
        <style>
        /* General app background */
        .stApp {
            background: linear-gradient(135deg, #F8F9FA, #E0F7FA);
        }

        /* Chat container */
        .chat-box {
            background: #FFFFFF;
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            height: 500px;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            justify-content: flex-start;
        }

        /* User messages */
        .user-msg {
            background-color: #DCF8C6;
            border-radius: 12px;
            padding: 10px 14px;
            margin: 6px 0;
            align-self: flex-end;
            max-width: 75%;
        }

        /* Bot messages */
        .bot-msg {
            background-color: #E9ECEF;
            border-radius: 12px;
            padding: 10px 14px;
            margin: 6px 0;
            align-self: flex-start;
            max-width: 75%;
        }

        /* Scrollbar styling */
        .chat-box::-webkit-scrollbar {
            width: 8px;
        }
        .chat-box::-webkit-scrollbar-thumb {
            background: #90CAF9;
            border-radius: 10px;
        }

        /* Input box */
        .stTextInput > div > div > input {
            border-radius: 10px;
            border: 1px solid #90CAF9;
            padding: 10px;
        }

        </style>
    """, unsafe_allow_html=True)

def render_chat(chat_log):
    chat_html = '<div class="chat-box" id="chat-container">'
    for sender, message, sentiment, polarity in chat_log:
        if sender == "You":
            chat_html += f'<div class="user-msg">🧍‍♂️ <b>You:</b> {message}</div>'
        else:
            chat_html += f'<div class="bot-msg">🤖 <b>Bot:</b> {message}</div>'
    chat_html += "</div>"

    # Auto-scroll script
    chat_html += """
    <script>
    const chatBox = window.parent.document.querySelector('.chat-box');
    if (chatBox) chatBox.scrollTop = chatBox.scrollHeight;
    </script>
    """

    st.markdown(chat_html, unsafe_allow_html=True)
