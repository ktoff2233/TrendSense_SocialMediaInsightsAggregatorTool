import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from model_helpers import convert_contents

load_dotenv()
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
default_system_instructions = '''
You are an expert marketing advisor of a business. Your job is to analyse the latest trends and answer questions accurately.
Keep your answers short unless told otherwise.
Always use up to date information.
Always respond in English.
Apply markdown for any formatting.
'''
default_model_max_tokens = 1000
default_model_temperature = 0.4
default_top_p = 0.95
default_top_k = 40

class Chatbot:
    def __init__(self, system_instruction=default_system_instructions,model_max_tokens=default_model_max_tokens, temperature = default_model_temperature, top_p = default_top_p, top_k = default_top_k):
        self.system_instruction = system_instruction
        self.model_max_tokens = model_max_tokens
        self.temperature = temperature
        self.top_p = top_p
        self.top_k = top_k
        self.client = genai.Client(api_key=GEMINI_API_KEY)
        self.model = self.client.chats.create(
            model="models/gemini-2.0-flash",
            config=types.GenerateContentConfig(
                system_instruction=self.system_instruction,
                max_output_tokens = self.model_max_tokens,
                temperature = self.temperature,
                top_p = self.top_p,
                top_k = self.top_k,
                response_modalities=["TEXT"]
            )
        )
        
    def chat(self, content_arr: list):
        """
        Send messages to the model while keeping in mind previous messages.
        
        Args:
            self: AIModel ref
            content_arr: List of text and/or valid urls to images/videos
        
        Returns:
            str: AI model's response to input content
        """
        return self.model.send_message(convert_contents(self.client, content_arr).parts).text

#bot = Chatbot()
#print(f"{bot.chat(["Hello!", "My name is Jhon"])}\n")
#print(f"{bot.chat(["Summarize this image", "https://pbs.twimg.com/media/GmJM2fnacAA9tCp.jpg"])}\n")
#print(f"{bot.chat(["How would people react to seeing that image?"])}\n")
#print(f"{bot.chat(["What is my name?"])}\n")