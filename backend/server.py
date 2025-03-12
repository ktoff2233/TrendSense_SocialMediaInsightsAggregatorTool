import sys, os, json
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

# Add the path to the large_language_models module
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'large_language_models')))
# Import AIModel class
# from large_language_models import text_analysis           # IntelliJ
import text_analysis                                        # VSCode

# Add the path to the Scraping module
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'scraping')))
# Import twitter API
# from scraping.twitter import TwitterAPI                   # IntelliJ    
from twitter import TwitterAPI                              # VSCode

# Initialize FastAPI app
app = FastAPI()
# Allow frontend to communicate with backend

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Allow only frontend origin
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

# Load AI model instance with default parameters
ai_model = text_analysis.AIModel() 

# Load TwitterAPI instance with default parameters
twitter_api = TwitterAPI()

# Define request body models for the API
class PromptRequest(BaseModel):
    prompt: str  # User input prompt for analysis

class ContentRequest(BaseModel):
    content: str  # Content that might be scraped or passed directly

# Root route to avoid 404 errors when visiting the base URL
@app.get("/")
def read_root():
    return {"message": "Welcome to the AI Analysis API!"}

# Retrieves saved trends already pulled from social media platforms during
# the last update call.
# Parameters:
#               platform: Optional parameter to filter trends by social media platform
# Returns:
#               JSON object containing the trends for the specified platform or all platforms
#               if no platform is specified
# Sample Call: http://127.0.0.1:8000/get_trends/?platform=twitter
@app.get("/get_trends/")
def get_trends(platform: str = Query(None, description="Optional social media platform to filter trends")):
    # TODO: Modify the endpoint to retrieve data from database instead of file
    # TODO: Modify endpoint to use a 'UserID' parameter to fetch trends for a specific user
    try:

        update_trending_tweets()

        with open("data/trends.json", "r") as file:
            data = json.load(file)

        if platform:
            if platform in data:
                return data[platform]
            else:
                raise HTTPException(status_code=404, detail="Platform not found")

        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# API endpoint to update trending tweets by calling the TwitterAPI getting
# the analyses of the tweets saving the results to the data>trends.json file
# Sample Call: http://
@app.get("/get_trending_tweets/")
def update_trending_tweets():
    # TODO: Modify the function to take social media as a parameter to allow fetching trends from other platforms
    try:
        # Call the TwitterAPI to get trending tweets in scraped_data.json
        twitter_api.update_trending_data(2)
        with open("data/scraped_data.json", "r") as file:
                scraped_data = json.load(file)

        # Parse the scraped_data.json file creating the trends.json file from the response of the AI model
        trends = {
            "userID": "123", #Default user ID # TODO: Update to user ID parameter
            "preferenceProfile": "a1b2c3d4", # TODO: Implement preference profile for accounts with overlapping trend preferences
            "lastUpdated": scraped_data["as_of"],
            "twitter" : [],
            "facebook" : [],
            "instagram" : [],
            "reddit" : [],
            "youtube" : []
        }
        for trend in scraped_data["trends"]:
            for post in trend["posts"]:
                impact = ""
                opportunity = ""
                risk = ""
                if "Impact" in post["ai_summary"]:
                    impact = post["ai_summary"].split("Impact")[1].split("Opportunities")[0].strip()
                if "Opportunities" in post["ai_summary"]:
                    opportunity = post["ai_summary"].split("Opportunities")[1].split("Risks")[0].strip()
                if "Risks" in post["ai_summary"]:
                    risk = post["ai_summary"].split("Risks")[1].strip()
                new_post = {
                    "trend": trend["name"],
                    "url": trend["url"],
                    "query": trend["query"],
                    "tweetID": "123456789",
                    "userID": "123456789",
                    "title": "Demo Title", # TODO: Update scraping code to include title in scraped content
                    "postDate": "2025-03-01T00:00:00Z", # TODO: Update scraping code to include post date in scraped content
                    "full_text": post["full_text"],
                    "ai_summary": impact,
                    "sentiment": "positive", # TODO: Get sentiment analysis from AI model
                    "rating" : 4.5, # TODO: Get from AI model
                    "opportunity": opportunity,
                    "risk": risk,
                    "statistics" : {
                        "tweet_volume": trend["tweet_volume"],
                        "favorite_count": post["favorite_count"],
                        "reply_count": post["reply_count"],
                        "retweet_count": post["retweet_count"],
                        "lang": post["lang"]
                    }
                }
                trends["twitter"].append(new_post)

        # Save the trends to the trends.json file
        with open("data/trends.json", "w") as file:
            json.dump(trends, file, indent=4)
        return trends
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# API endpoint to analyse content (for direct user input prompt)
@app.post("/analyse_user_prompt/")
async def analyse_prompt(request: PromptRequest):
    try:
        # Call the AI model to generate content analysis based on the user prompt
        result = ai_model.generate_content_analysis(request.prompt)
        return {"analysis": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# API endpoint to analyse content (for scraped or backend data)
@app.post("/analyse_content/")
async def analyse_content(request: ContentRequest):
    try:
        # Call the AI model to generate content analysis based on the scraped data
        result = ai_model.generate_content_analysis(request.content)
        return {"analysis": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Combine both endpoints into one
@app.post("/analyse/")
async def analyse(request: ContentRequest = None, prompt_request: PromptRequest = None):
    try:
        # If content is passed (from scraping)
        if request and request.content:
            result = ai_model.generate_content_analysis(request.content)
        # If prompt is passed (from user input)
        elif prompt_request and prompt_request.prompt:
            result = ai_model.generate_content_analysis(prompt_request.prompt)
        else:
            raise HTTPException(status_code=400, detail="Either content or prompt is required")
        
        return {"analysis": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


update_trending_tweets()