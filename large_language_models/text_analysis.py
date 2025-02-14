import os
import time
from datetime import date
from google.genai import types

from dotenv import load_dotenv
from google import genai

load_dotenv()
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
default_system_instructions = "Analyze the potential impact of the following content on businesses and marketing strategies. Identify key opportunities or risks for brands based on the people and items mentioned in less than 20 lines."
default_model_max_tokens = 200
default_model_temperature = 0.5
default_top_p = 0.95
default_top_k = 64



class AIModel:
    def __init__(self, system_instruction=default_system_instructions,model_max_tokens=default_model_max_tokens, temperature = default_model_temperature, top_p = default_top_p, top_k = default_top_k):
        self.system_instruction = system_instruction
        self.model_max_tokens = model_max_tokens
        self.temperature = temperature
        self.top_p = top_p
        self.top_k = top_k
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def __repr__(self):
        return f"AIModel(\n\tsystem_instructions={repr(self.system_instruction)}\n\tmodel_max_tokens={repr(self.model_max_tokens)}\n\ttemperature={self.temperature})"

    def generate_content_analysis(self, prompt, log=False):
        response = self.client.models.generate_content(
            model="gemini-2.0-flash",
            contents=[prompt],
            config=types.GenerateContentConfig(
                system_instruction=self.system_instruction,
                max_output_tokens = self.model_max_tokens,
                temperature = self.temperature,
                top_p = self.top_p,
                top_k = self.top_k,
            )).text
        
        if log:
            os.makedirs("output", exist_ok=True)
            f = open(f"output/{time.strftime("%Y-%m-%d--%H-%M-%S")}.md", "w")
            f.write(response)
            f.close()
        
        return response

'''
Have to recheck the cached list after the 20th to see if gemini 2.0 has caching
for m in client.models.list():
    for action in m.supported_actions:
        if action == "createCachedContent":
            print(m.name)
            break
'''
'''
# For self testing 
instruction_1 = "Categorize the following content into one of these categories: News, Products, Internet Culture, Entertainment, Social Issues, Technology, Business, or Music. Return the most relevant category and a brief overview highlighting the key areas of focus."
content_1 = "Kendrick Lamar and the whole Super Bowl stadium screaming 'A Minor'"
content_2 = "A lot of ppl think Kendrick was talking to drake, but he was really talking to trump the whole time U+1F602U+1F602..Samuel L.Jackson popping up out of nowhere solidified it U+1F602U+1F602U+1F602"
content_3 = "Serena Williams crip walking to 'Not like us' during the Superbowl Halftime Show"
content_4 = "Drake calling his lawyers after the halftime show"
content_5 = "#SuperBowlLIX #KendrickLamar #HalftimeShow #NotLikeUs #SZA #SerenaWilliams #SamuelLJackson"
model1 = AIModel(temperature=0.8, top_k=100 ,top_p=0.9)
print(model1.generate_content_analysis(content_3))
model2 = AIModel(system_instruction= instruction_1, temperature=0.4)
print(model2.generate_content_analysis(content_2))
'''