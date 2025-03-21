import os

from dotenv import load_dotenv
from google import genai

load_dotenv()
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

class ChatBot:
    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)
        self.model = self.client.chats.create(model="models/gemini-2.0-flash")
        
    def chat(self, msg):
        return self.model.send_message(msg).text

bot = ChatBot()
print(f"{bot.chat("Hello!")}\n")
print(f"{bot.chat("My name is Jhon")}\n")
print(f"{bot.chat("What is my name?")}\n")