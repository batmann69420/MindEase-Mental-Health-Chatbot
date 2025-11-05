import google.generativeai as genai
from textblob import TextBlob
import pandas as pd
import os
from dotenv import load_dotenv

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

def save_to_csv(chat_log):
    os.makedirs("chat_logs", exist_ok=True)
    file_path = "chat_logs/chat_history.csv"
    df = pd.DataFrame(chat_log, columns=["Sender", "Message", "Sentiment", "Polarity"])
    df.to_csv(file_path, index=False)
    return file_path
