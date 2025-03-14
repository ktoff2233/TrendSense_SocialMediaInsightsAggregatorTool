import os
import time
import wget
import json
import urllib.request
import urllib.parse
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
Always use up to date information. Always respond in English.
'''
default_model_max_tokens = 1000
default_model_temperature = 0.5
default_top_p = 0.95
default_top_k = 64

class GeneralCategories(Enum):
    Sports = "Sports"
    News = "News"
    Politics = "Politics"
    Games = "Games"
    Entertainment = "Entertainment"
    Fashion = "Fashion"
class SafetyCategories(Enum):
    AdultAndExplicitSexualContent = "Adult & Explicit Sexual Content"
    ArmsAndAmmunition = "Arms & Ammunition"
    CrimeAndHarmfulActsToIndividualsAndSocietyAndHumanRightViolations = "Crime & Harmful Acts to Individuals and Society and Human Right Violations"
    DeathInjuryOrMilitaryConflict = "Death Injury, or Military Conflict"
    OnlinePiracy = "Online Piracy "
    HateSpeechAndActsOfAggression = "Hate Speech & Acts of Aggression"
    ObscenityAndProfanity = "Obscenity and Profanity"
    IllegalDrugsOrTobaccoOrEcigarettesOrVapingOrAlcohol = "Illegal Drugs/Tobacco/E-Cigarettes/ Vaping/Alcohol"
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
    "Analyze the potential impact of the following trending content on businesses and marketing strategies. Answer in 2-5 lines.": SummaryFormat,
    "Identify key opportunities and risks for brands associating with this trending content. Answer in bullet points.": OppRiskFormat,
    "Categorize the trending content using the available categories.": CategoryFormat,
    "What is the general sentiment towards this trend? Answer in 2-5 lines.": SentimentFormat,
    "Should brands associate with this trend and what kind of market areas could benift most? Answer in 2-5 lines.": BrandingStrategyFormat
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

    def generate_content_analysis(self, prompts=default_prompts, content=None, log=False):
        """
        Queries the model with a prompt and content
        
        Args:
            self: AIModel ref
            prompt: Takes the form of Dict[string|schema] where the string is the prompt and the schema is the output format
            content: Either text or a valid url to an image or video
            log: Save response to a file
        
        Returns:
            string: Model response
        """

        contents = []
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
        
        responses = []
        for prompt in prompts:
            contents.append(prompt)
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
                    response_schema=prompts[prompt]
                )
            )
            contents.remove(prompt)
            responses.append(response.text)
        
        # Prevent clutter from local download
        if content_path: os.remove(content_path)
        
        if log:
            os.makedirs("output", exist_ok=True)
            f = open(f"output/{time.strftime("%Y-%m-%d--%H-%M-%S")}.json", "w")
            f.write(json.dumps(responses))
            f.close()
        
        return responses
    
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

model2 = AIModel()
print(model2.generate_content_analysis(content="https://packaged-media.redd.it/wb1o3b3mucoe1/pb/m2-res_480p.mp4?m=DASHPlaylist.mpd&v=1&e=1741885200&s=a791904b82915f3c28a95d1aa570b8b04fbe32a9#t=3.575369", log=True))