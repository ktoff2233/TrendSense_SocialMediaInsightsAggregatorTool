import os
import time
import pathlib
import requests
import wget
import urllib.request
import urllib.parse
from pydantic import BaseModel, Field, validator
from datetime import date
from google.genai import types

from dotenv import load_dotenv
from google import genai
from typing import List


load_dotenv()
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
default_system_instructions = '''
Analyze the potential impact of the following content on businesses and marketing strategies. 
Identify key opportunities or risks for brands based on the people and items and any other relevant information (opportunities and risks must always be provided).
Provide the safety categories that the content violates.
If you have no information on one of the schema categories put None as the value
Use up to date sources.
'''
default_model_max_tokens = 1000
default_model_temperature = 0.5
default_top_p = 0.95
default_top_k = 64
class SummaryFormat(BaseModel):
    Summary: str
    SafetyCategory: str
    GeneralImpact: str
    Opportunities: str
    Risks: str
    GeneralBrandingStrategy:str
    Other: str

class AIModel:
    def __init__(self, system_instruction=default_system_instructions,model_max_tokens=default_model_max_tokens, temperature = default_model_temperature, top_p = default_top_p, top_k = default_top_k):
        self.system_instruction = system_instruction
        self.model_max_tokens = model_max_tokens
        self.temperature = temperature
        self.top_p = top_p
        self.top_k = top_k
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def __repr__(self):
        return f"AIModel(\n\tsystem_instructions={repr(self.system_instruction)}\n\tmodel_max_tokens={repr(self.model_max_tokens)}\n\ttemperature={self.temperature}\n\ttop_p={self.top_p}\n\ttop_k={self.top_k})"

    def generate_content_analysis(self, prompt, content=None, log=False):
        """
        Queries the model with a prompt and content
        
        Args:
            self: AIModel ref
            prompt: String query
            content: Either text or a valid url to an image or video
            log: Save response to a file
        
        Returns:
            string: Model response
        """
        if not prompt or prompt == "":
            raise ValueError("Please enter a valid prompt!")
        contents = [prompt]
        
        content_path = None
        # If content is a url upload to client files
        if uri_validator(content):
            content_path = wget.download(content) # Download locally
            content = self.client.files.upload(file=content_path) # Up to 20GB for project, 2GB max single file, stored for 48h

            # Wait for media to be available
            while content.state.name == "PROCESSING":
                time.sleep(1)
                content = self.client.files.get(name=content.name)

            if content.state.name == "FAILED":
                raise ValueError(content.state.name)
        
        if content:
            contents.append(content)
        # Cant support grounding and response schema
        response = self.client.models.generate_content(
            model="gemini-2.0-flash",
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=self.system_instruction,
                max_output_tokens = self.model_max_tokens,
                temperature = self.temperature,
                top_p = self.top_p,
                top_k = self.top_k,
                #tools=[types.Tool(google_search=types.GoogleSearch())],
                response_modalities=["TEXT"],
                response_mime_type="application/json",
                response_schema=SummaryFormat
        ))
        # Prevent clutter from local download
        if content_path: os.remove(content_path)
        
        if log:
            os.makedirs("output", exist_ok=True)
            f = open(f"output/{time.strftime("%Y-%m-%d--%H-%M-%S")}.md", "w")
            f.write(response.text)
            f.close()
        
        return response.text
    
def uri_validator(uri):
    try:
        result = urllib.parse.urlparse(uri)
        return all([result.scheme, result.netloc])
    except AttributeError:
        return False

instruction_1 = "Categorize the following content into one of these categories: News, Products, Internet Culture, Entertainment, Social Issues, Technology, Business, or Music. Return the most relevant category and a brief overview highlighting the key areas of focus."
content_1 = "Kendrick Lamar and the whole Super Bowl stadium screaming 'A Minor'"
content_2 = "A lot of ppl think Kendrick was talking to drake, but he was really talking to trump the whole time U+1F602U+1F602..Samuel L.Jackson popping up out of nowhere solidified it U+1F602U+1F602U+1F602"
content_3 = "Serena Williams crip walking to 'Not like us' during the Superbowl Halftime Show"
content_4 = "Drake calling his lawyers after the halftime show"
content_6 = "DOGE (Department of government efficiency) ending social security"
content_5 = "#SuperBowlLIX #KendrickLamar #HalftimeShow #NotLikeUs #SZA #SerenaWilliams #SamuelLJackson"
to_analyse = ['Super Bowl LIX: The Eagles dominant win as well as Kendrick Lamar\'s halftime show',
               'Duolingo bird dying',
               'Drake new album',
               'Bianca Censori\'s Grammy Outfit',
               'Black History Month',
               'The Pope\'s Health: Reports about the Pope spending a night in the hospital and continuing therapy',
               'Trump and the Gulf of America',
               'Trump\'s pardons: former Illinois governor Rod Blagojevich (8 years for corruption) and Ross Ulbricht (life in prison for Silk Road)',
               '4 nations face-off: Canada boos US national anthem, 3 fights in first 9 seconds',
               'SNL 50th anniversary and Ryan Reynolds makes joke about ongoing legal battle',
               'Elon Musk and DOGE',
               'Elon Musk has offered to give Wikipedia 1 billion dollars to change their name to "Dickipedia"',
               'Zelenskyy demands Ukraine be involved in peace talks between Russia and US',
               'Army Helicopter mid-air crash with American Airlines regional jet, causing both to plunge into the Potomac River, 0 survivors']
#
# model2 = AIModel()
# print(model2.generate_content_analysis("Captain America Brave New World is not great"))
#



'''
#Have to recheck the cached list after the 20th to see if gemini 2.0 has caching
client = genai.Client(api_key=GEMINI_API_KEY)

for m in client.models.list():
    for action in m.supported_actions:
        if action == "createCachedContent":
            print(m.name)
            break
'''

'''
# Using media

## Model setup
model = AIModel()

## Images with URL
imageURL = "https://t3.ftcdn.net/jpg/02/36/99/22/360_F_236992283_sNOxCVQeFLd5pdqaKGh8DRGMZy7P4XKm.jpg"
image = types.Part.from_bytes(data=requests.get(imageURL).content, mime_type="image/jpeg")
model.generate_content_analysis("What is the content of this image?", image, True)

## Images with path
image_path = "path/to/image.*"
image = types.Part.from_bytes(data=pathlib.Path(image_path).read_bytes(), mime_type="image/*")
model.generate_content_analysis("What is the content of this image?", image, True)
# or
file_ref = model.client.files.upload(file=image_path) # Up to 20GB for project, 2GB max single file, stored for 48h
model.generate_content_analysis("What is the content of this image?", file_ref, True)
# Remove image, probably not necessary since we have 20GB and they are delete in 48h
model.client.files.delete(file_ref.name)

## Videos
# Upload video
print("Uploading file...")
video_path = "path/to/video.mp4"
video_file = model.client.files.upload(file=video_path) # Up to 20GB for project, 2GB max single file, stored for 48h
print(f"Completed upload: {video_file.uri}")

# Wait for video to be available
while video_file.state.name == "PROCESSING":
    print('.', end='')
    time.sleep(1)
    video_file = model.client.files.get(name=video_file.name)
    
if video_file.state.name == "FAILED":
    raise ValueError(video_file.state.name)

model.generate_content_analysis("What is the content of the video?", video_file, True)
# Remove video, probably not necessary since we have 20GB and they are delete in 48h
model.client.files.delete(name=video_file.name)
'''