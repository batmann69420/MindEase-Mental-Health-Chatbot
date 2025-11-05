import streamlit as st
import google.generativeai as genai
from textblob import TextBlob
import pandas as pd
import os
from dotenv import load_dotenv
import ui  # 👈 Import the UI module

# Load environment and configure Gemini
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

def generate_response(prompt):
    try:
        model = genai.GenerativeModel("models/gemini-2.5-flash")
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"❌ Error: {str(e)}"

def analyze_sentiment(text):
    from textblob import TextBlob
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    if polarity > 0.5:
        return "Very Positive", polarity
    elif 0.1 < polarity <= 0.5:
        return "Positive", polarity
    elif -0.1 <= polarity <= 0.1:
        return "Neutral", polarity
    elif -0.5 < polarity < -0.1:
        return "Negative", polarity
    else:
        return "Very Negative", polarity

def provide_coping_strategy(sentiment):
    strategies = {
        "Very Positive": "Keep up the positive energy!",
        "Positive": "That’s great! Stay happy.",
        "Neutral": "Try doing something relaxing.",
        "Negative": "Take a break and care for yourself.",
        "Very Negative": "Please reach out to someone you trust."
    }
    return strategies.get(sentiment, "Keep going — you’re doing your best!")

def save_to_csv():
    os.makedirs("chat_logs", exist_ok=True)
    file_path = "chat_logs/chat_history.csv"
    df = pd.DataFrame(st.session_state["chat_log"], columns=["Sender", "Message", "Sentiment", "Polarity"])
    df.to_csv(file_path, index=False)
    return file_path

def display_disclaimer():
    st.sidebar.markdown("<h2 style='color:#FF5733;'>Data Privacy Disclaimer</h2>", unsafe_allow_html=True)
    st.sidebar.markdown(
        "<span style='color:#FF5733;'>Your chat data is stored locally in chat_logs/chat_history.csv. "
        "Nothing is uploaded. Avoid sharing personal info.</span>", unsafe_allow_html=True
    )

# 🧩 App layout
ui.setup_page()
st.title("🧠 MindEase GPT")

if "chat_log" not in st.session_state:
    st.session_state["chat_log"] = []

user_message = st.text_input("Type your message:")

if st.button("Send") and user_message:
    sentiment, polarity = analyze_sentiment(user_message)
    st.session_state["chat_log"].append(("You", user_message, sentiment, polarity))

    bot_reply = generate_response(user_message)
    st.session_state["chat_log"].append(("Bot", bot_reply, "", ""))

    save_to_csv()

# 🗨️ Display chat with auto-scroll
ui.render_chat(st.session_state["chat_log"])

# Sidebar
st.sidebar.title("🆘")
st.sidebar.write("If you need help:")
st.sidebar.write("1️⃣ National Suicide Prevention Lifeline: 1-800-273-8255")
st.sidebar.write("2️⃣ Crisis Text Line: Text 'HELLO' to 741741")
#st.sidebar.write("[More Resources](https://www.mentalhealth.gov/get-help/immediate-help)")
#display_disclaimer()
