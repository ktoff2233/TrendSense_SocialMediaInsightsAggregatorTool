import os
import subprocess
import time
import json
import validators
import requests
import wget
from google.genai.types import GenerateContentResponse
from pydantic import BaseModel, Field, validator
from google.genai import types

from dotenv import load_dotenv
from google import genai
from typing import List
from enum import Enum


load_dotenv()
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
default_system_instructions = '''
You are an expert marketing advisor of a business. Your job is to analyse the latest trends and answer questions accurately.
Always use up to date information. Always respond in English. Apply markdown for any formatting.
'''
default_model_max_tokens = 1000
default_model_temperature = 0.4
default_top_p = 0.95
default_top_k = 40

class GeneralCategories(Enum):
    Sports = "Sports"
    News = "News"
    Politics = "Politics"
    Games = "Games"
    Entertainment = "Entertainment"
    Fashion = "Fashion"
    Music = "Music"
    Comedy = "Comedy"
    Meme = "Meme"
    Video = "Video"
    Technology = "Technology"
    Business = "Business"
    Other = "Other"
class SafetyCategories(Enum):
    AdultAndExplicitSexualContent = "Adult & Explicit Sexual Content"
    ArmsAndAmmunition = "Arms & Ammunition"
    CrimeAndHarmfulActsToIndividualsAndSocietyAndHumanRightViolations = "Crime & Harmful Acts to Individuals and Society and Human Right Violations"
    DeathInjuryOrMilitaryConflict = "Death Injury, or Military Conflict"
    OnlinePiracy = "Online Piracy "
    HateSpeechAndActsOfAggression = "Hate Speech & Acts of Aggression"
    ObscenityAndProfanity = "Obscenity and Profanity"
    IllegalDrugsOrTobaccoOrEcigarettesOrVapingOrAlcohol = "Illegal Drugs/Tobacco/E-Cigarettes/Vaping/Alcohol"
    SpamOrHarmfulContent = "Spam or Harmful Content"
    Terrorism = "Terrorism"
    SensitiveSocialIssues = "Sensitive Social Issues"
class SummaryFormat(BaseModel):
    Summary: str
class CategoryFormat(BaseModel):
    GeneralCategories: List[GeneralCategories]
    SafetyCategories: List[SafetyCategories]
class OppRiskFormat(BaseModel):
    Opportunities: str
    Risks: str
class SentimentFormat(BaseModel):
    Sentiment: str
class BrandingStrategyFormat(BaseModel):
    GeneralBrandingStrategy: str

default_prompts = {
    "Summarize the provided trending content. Answer in 2-5 lines.": SummaryFormat,
    "Identify key opportunities and risks for brands associating with this trending content. Answer in bullet points.": OppRiskFormat,
    "Categorize the trending content using the available categories.": CategoryFormat,
    "What would be the general public's sentiment towards this trend? Answer in 2-5 lines.": SentimentFormat,
    "Should brands associate with this trend and what kind of market areas could benefit most? Answer in 2-5 lines.": BrandingStrategyFormat
}


def check_mime(mime: str) -> bool:
    valid_images = ['image/png', 'image/jpeg', 'image/webp', 'image/heic', "image/heif"]
    valid_videos = ['video/mp4', 'video/mpeg', 'video/mov', 'video/avi', 'video/x-flv', 'video/mpg', 'video/webm', 'video/wmv', 'video/3gpp']
    if mime in valid_images or mime in valid_videos:
        return True
    return False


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

    def generate_content_analysis(self, content_arr: list, prompts: list=default_prompts, log: bool=False):
        """
        Queries the model with a series of prompts relating to the input content
        
        Args:
            self: AIModel ref
            content_arr: List of text or valid url to image/video
            prompts: Takes the form of dict[string|schema] where the string is the prompt and the schema is the output format
            log: Save responses to a file in JSON
        
        Returns:
            list[JSON]: A list of JSON objects containing responses to corresponding input prompts
        """
        responses = []
        # if content contains just a YouTube URL
        if len(content_arr) == 1 and content_arr[0].startswith("https://www.youtube.com/watch?v="):
            for prompt in prompts:
                print(prompt)
                response = self.client.models.generate_content(
                    model="models/gemini-2.0-flash",
                    contents=types.Content(
                        parts=[
                            types.Part(text=prompt),
                            types.Part(file_data=types.FileData(file_uri=content_arr[0]))
                        ]
                    ),
                    config=types.GenerateContentConfig(
                        system_instruction=self.system_instruction,
                        max_output_tokens = self.model_max_tokens,
                        temperature = self.temperature,
                        top_p = self.top_p,
                        top_k = self.top_k,
                        response_modalities=["TEXT"],
                        response_mime_type="application/json",
                        response_schema=prompts[prompt]
                    )
                )
                print("  "+response.text)
                responses.append(response.text)
        # if content contains multiple media (e.g. tweet text + attached media)
        elif len(content_arr) >= 1:
            contents = []
            for content in content_arr:
                # Is text
                if not validators.url(content):
                    contents.append(content)
                # Is video or image
                else:
                    user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
                    subprocess.run([
                        "wget",
                        "--user-agent=" + user_agent,
                        "--no-clobber",
                        "-P", "temp_downloads/",
                        content
                    ])

                    print("Uploading file...")
                    # TODO: pass correct file path to upload()
                    file = self.client.files.upload(file="temp_downloads/Gugr2tlMmBL8uaPh.mp4")

                    if not check_mime(file.mime_type):
                        print(f"{file.mime_type}: Unsupported file type")
                        continue

                    # If video wait until uploaded
                    if file.mime_type.startswith("video/"):
                        while file.state.name == "PROCESSING":
                            print('.', end='')
                            time.sleep(1)
                            file = self.client.files.get(name=file.name)

                        if file.state.name == "FAILED":
                            print(f"{file.uri}: Upload failed")
                            continue

                    print(f"Completed upload: {file.uri}")
                    contents.append(file)

            for prompt in prompts:
                # Can't support grounding and response schema
                response = self.client.models.generate_content(
                    model="models/gemini-2.0-flash",
                    contents=[prompt]+contents,
                    config=types.GenerateContentConfig(
                        system_instruction=self.system_instruction,
                        max_output_tokens = self.model_max_tokens,
                        temperature = self.temperature,
                        top_p = self.top_p,
                        top_k = self.top_k,
                        #tools=[types.Tool(google_search=types.GoogleSearch())],
                        response_modalities=["TEXT"],
                        response_mime_type="application/json",
                        response_schema=prompts[prompt]
                    )
                )
                responses.append(response.text)
        
        if log:
            os.makedirs("output", exist_ok=True)
            f = open(f"output/{time.strftime("%Y-%m-%d--%H-%M-%S")}.json", "w")
            f.write(json.dumps(responses))
            f.close()
        
        return responses


model = AIModel()
tweet = [
    "ยัยเนวอ้อนบี๋มาก ติดแฟรมากล้วยยย🫠 NEW LINEUP WITH ZNN #DMDLINEUP2025",
    "https://video.twimg.com/ext_tw_video/1892545195285282816/pu/vid/avc1/720x1280/Gugr2tlMmBL8uaPh.mp4",
    "https://pbs.twimg.com/media/GkOr0_9WIAAcKRW.jpg",
    "https://pbs.twimg.com/media/GkOr0_1W0AA-AAg.jpg"
]

print(model.generate_content_analysis(content_arr=tweet))