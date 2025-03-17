import os
import time
import json
import validators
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

    def generate_content_analysis(self, content=None, prompts=default_prompts, log=False):
        """
        Queries the model with a series of prompts relating to the input content
        
        Args:
            self: AIModel ref
            content: Either text or a valid url to an image or video
            prompts: Takes the form of dict[string|schema] where the string is the prompt and the schema is the output format
            log: Save responses to a file in JSON
        
        Returns:
            list[JSON]: A list of JSON objects containing responses to corresponding input prompts
        """

        contents = []
        responses = []
        # If content is a YouTube URL
        if youtube_url_validator(content):
            for prompt in prompts:
                print(prompt)
                response = self.client.models.generate_content(
                    model="models/gemini-2.0-flash",
                    contents=types.Content(
                        parts=[
                            types.Part(text=prompt),
                            types.Part(file_data=types.FileData(file_uri=content))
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
        elif content:
            contents.append(content)
            for prompt in prompts:
                contents.append(prompt)
                # Cant support grounding and response schema
                response = self.client.models.generate_content(
                    model="models/gemini-2.0-flash",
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
                        response_schema=prompts[prompt]
                    )
                )
                contents.remove(prompt)
                responses.append(response.text)
        
        if log:
            os.makedirs("output", exist_ok=True)
            f = open(f"output/{time.strftime("%Y-%m-%d--%H-%M-%S")}.json", "w")
            f.write(json.dumps(responses))
            f.close()
        
        return responses
    
def youtube_url_validator(uri):
    if uri.startswith("https://www.youtube.com/watch?v="):
        if not validators.url(uri): print("Invalid video ID")
        else: return True
    else:
        print("Must be a valid YouTube URL")
        return False

model = AIModel()
print(model.generate_content_analysis(content="https://www.dailymotion.com/video/x9g7mak"))