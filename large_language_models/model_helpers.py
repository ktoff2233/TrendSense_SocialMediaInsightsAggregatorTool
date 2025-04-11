import os
import time
import subprocess
import validators

from google import genai
from google.genai import types
from pydantic import BaseModel
from urllib.parse import urlparse
from typing import List
from enum import Enum

from helpers import get_timestamp_now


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
    Environmental_Awareness = "Environmental Awareness"
    Climate_Change_Concerns = "Climate Change Concerns"
    Other = "Other"

class SafetyCategories(Enum):
    AdultAndExplicitSexualContent = "Adult & Explicit Sexual Content"
    ArmsAndAmmunition = "Arms & Ammunition"
    CrimeAndHarmfulActsToIndividualsAndSocietyAndHumanRightViolations = "Crime & Harmful Acts to Individuals and Society and Human Right Violations"
    DeathInjuryOrMilitaryConflict = "Death Injury, or Military Conflict"
    OnlinePiracy = "Online Piracy"
    HateSpeechAndActsOfAggression = "Hate Speech & Acts of Aggression"
    ObscenityAndProfanity = "Obscenity and Profanity"
    IllegalDrugsOrTobaccoOrEcigarettesOrVapingOrAlcohol = "Illegal Drugs/Tobacco/E-Cigarettes/Vaping/Alcohol"
    SpamOrHarmfulContent = "Spam or Harmful Content"
    Terrorism = "Terrorism"
    SensitiveSocialIssues = "Sensitive Social Issues"
    Environmental_Misinformation = "Environmental Misinformation"
    Eco_Terrorism = "Eco-Terrorism"
    Other = "Other"

class TrendName(BaseModel):
    Name: str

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

valid_images = ['image/png', 'image/jpeg', 'image/webp', 'image/heic', "image/heif"]
valid_videos = ['video/mp4', 'video/mpeg', 'video/mov', 'video/avi', 'video/x-flv', 'video/mpg', 'video/webm', 'video/wmv', 'video/3gpp']

def check_mime(mime: str) -> bool:
    if mime in valid_images or mime in valid_videos:
        return True
    return False

def convert_contents(client: genai.Client, content_arr: list):
    """
        Converts different forms of content into data the AI model can understand.
        Note that only one YouTube url can be used in a request, any additional
        YouTube urls will be skipped.
        
        Args:
            self: AIModel ref
            content_arr: List of text and/or valid urls to images/videos
        
        Returns:
            Content: Contains parts that correspond to the input content
    """
    contents = types.Content()
    contents.parts = []
    yt_video_uploaded = False # Only 1 yt video per request

    for content in content_arr:
        # Is text (if list then flatten to text)
        if not validators.url(content):
            if isinstance(content, list):
                content = ", ".join(content)
            contents.parts.append(types.Part(text=content))
        
        # Is YouTube video
        elif content.startswith("https://www.youtube.com/"):
            if not yt_video_uploaded:
                contents.parts.append(types.Part(file_data=types.FileData(file_uri=content)))
                yt_video_uploaded = True
            else:
                continue # Currently implementation does not allow downloading videos, so skip over extra ones
        
        # Is video or image
        else:
            user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
            content_path = "https://"+urlparse(content).netloc+urlparse(content).path
            download = subprocess.run([
                "wget",
                "--user-agent=" + user_agent,
                "--no-clobber",
                "-P", "temp_downloads/",
                content_path
            ], capture_output=True, text=True)

            if download.returncode != 0:
                print(f"Download failed\n{download.stderr}")
                continue

            basename = "temp_downloads/"+os.path.basename(urlparse(content).path.rstrip("/"))
            if os.path.isfile("temp_downloads/index.html"):
                basename = f"temp_downloads/tiktok-{get_timestamp_now()}.mp4"
                os.rename("temp_downloads/index.html", basename)
            file = client.files.upload(file=basename)
            
            if not check_mime(file.mime_type):
                print(f"{file.mime_type}: Unsupported file type")
                continue
            
            # If video wait until uploaded
            if file.mime_type.startswith("video/"):
                while file.state.name == "PROCESSING":
                    print('.', end='')
                    time.sleep(1)
                    file = client.files.get(name=file.name)
            
                if file.state.name == "FAILED":
                    print(f"{file.uri}: Upload failed")
                    continue
            
            print(f"Completed upload: {file.uri}")
            contents.parts.append(types.Part(file_data=types.FileData(file_uri=file.uri)))
    
    return contents