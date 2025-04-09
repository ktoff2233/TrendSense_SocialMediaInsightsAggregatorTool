import os
import time
import json
import urllib

from dotenv import load_dotenv
from google import genai
from google.genai import types
from model_helpers import convert_contents, TrendName, SummaryFormat, OppRiskFormat, CategoryFormat, SentimentFormat, BrandingStrategyFormat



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

default_prompts = {
    "Give a name to the trend you identify from this media. Your answer must contain only that name in less than 5 words.": TrendName,
    "Summarize the provided trending content. Answer in 2-5 lines.": SummaryFormat,
    "Identify key opportunities and risks for brands associating with this trending content. Answer in bullet points.": OppRiskFormat,
    "Categorize the trending content using the available categories.": CategoryFormat,
    "What is the general public's sentiment towards this trend? Answer in 2-5 lines.": SentimentFormat,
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

    def generate_content_analysis(self, content_arr: list, prompts: list=default_prompts, log: bool=False):
        """
        Queries the model with a series of prompts relating to the input content.
        
        Args:
            self: AIModel ref
            content_arr: List of text and/or valid urls to images/videos
            prompts: Takes the form of dict[string|schema] where the string is the prompt and the schema is the output format
            log: Save responses to a file in JSON
        
        Returns:
            list[JSON]: A list of JSON objects containing responses to corresponding input prompts
        """
        responses = []
        contents = convert_contents(self.client, content_arr)
        for prompt in prompts:
            contents.parts.insert(0, types.Part(text=prompt))
            # Can't support grounding and response schema
            retry = True
            while retry:
                try:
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
                    retry = False
                    responses.append(json.loads(response.text))
                except Exception as e:
                    print(e)
                    time.sleep(35)
            contents.parts.remove(types.Part(text=prompt))
        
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
#
# model2 = AIModel()
# print(model2.generate_content_analysis("Captain America Brave New World is not great"))
# #
#
# model = AIModel()
# tweet = [
#     "YOU MAGA SAID TRUMP WAS A \"NO WARS\" PRESIDENT AND HE'S ALREADY BOMBING YEMEN IN LESS THAN 2 MONTHS, YOU FELL FOR IT AGAIN, MORONS",
#     "https://pbs.twimg.com/media/GmJM2fnacAA9tCp.jpg",
# ]
#
# #print(model.generate_content_analysis(content_arr=tweet))