import os
from google.genai import types

from dotenv import load_dotenv
from google import genai

load_dotenv()
gemini_api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=gemini_api_key)
content_1 = "Kendrick Lamar and the whole Super Bowl stadium screaming 'A Minor'"
content_2 = "A lot of ppl think Kendrick was talking to drake, but he was really talking to trump the whole time U+1F602U+1F602..Samuel L.Jackson popping up out of nowhere solidified it U+1F602U+1F602U+1F602"
content_3 = "Serena Williams crip walking to 'Not like us' during the Superbowl Halftime Show"
content_4 = "Drake calling his lawyers after the halftime show"
content_5 = "#SuperBowlLIX #KendrickLamar #HalftimeShow #NotLikeUs #SZA #SerenaWilliams #SamuelLJackson"

# Assign system instructions to variables
instruction_1 = "Categorize the following content into one of these categories: News, Products, Internet Culture, Entertainment, Social Issues, Technology, Business, or Music. Return the most relevant category and a brief overview highlighting the key areas of focus in 2 lines."
instruction_2 = "Perform sentiment analysis on the provided trend content. Determine if the sentiment is Positive, Negative, or Neutral, and provide an in-depth explanation of why in 2 lines."
instruction_3 = "Assess the virality potential of the following trend. Rate it on a scale of 1 to 10 (1 = Low, 10 = High). Consider factors such as engagement metrics, novelty, and cultural relevance."
instruction_4 = "Analyze the potential impact of the following content on businesses and marketing strategies. Identify key opportunities or risks for brands based on the people and items mentioned in 2 lines."
instruction_5 = "Classify the following hashtags based on their topic into categories like News, Entertainment, Social Issues, Technology, Business, Lifestyle, Memes, or Sports. If the hashtag is ambiguous, infer its meaning based on common usage in 2 lines."

# List of content pieces to analyze
contents = [
    content_1,
    content_2,
    content_3,
    content_4,
    content_5
]

# List of system instructions
system_instructions = [
    instruction_1,
    instruction_2,
    instruction_3,
    instruction_4,
    instruction_5
]


model_max_tokens = 200

for prompt, instruction in zip(contents[3:], system_instructions[3:]):
   response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents=[prompt],
    config=types.GenerateContentConfig(
        system_instruction=instruction,
        max_output_tokens = model_max_tokens,
        temperature = 0.3))
   print(f"Response for prompt: {prompt}")
   print(response.text)
   print("-" * 20)



