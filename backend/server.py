import sys, os, json
from datetime import datetime, timedelta
from fastapi import FastAPI, HTTPException, Query, Depends
from pydantic import BaseModel
import mysql.connector
#from apscheduler.schedulers.background import BackgroundScheduler
#from database import get_trend_by_platform_date, insert_twitter_trend_data, insert_trending_content_summary, get_db, get_twitter_trend_data
from database import *
import calendar
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
#
#
# # Add paths to necessary modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', "large_language_models")))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', "scraping")))
#from large_language_models import text_analysis           # IntelliJ)
import text_analysis                                        # VSCode
#
#from scraping.twitter import TwitterAPI                   # IntelliJ
from twitter import TwitterAPI                              # VSCode

# ---------------------------------------------------------------
# Server Configuration
# ---------------------------------------------------------------
app = FastAPI()

# Initialize AI Model and Twitter API
ai_model = text_analysis.AIModel()
#twitter_api = TwitterAPI()
origins = ["http://localhost:3000", "*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
#---------------------------------------------------------------
# Request Body Models
#---------------------------------------------------------------
class PromptRequest(BaseModel):
    """Define request body models for the API"""
    prompt: str  # User input prompt for analysis
class ContentRequest(BaseModel):
    content: str  # Content that might be scraped or passed directly
#
# ---------------------------------------------------------------
# API Endpoints:
# ---------------------------------------------------------------
@app.get("/")
def read_root():
    """Root endpoint for the API"""
    return {"message": "Welcome to the AI Analysis API!"}

@app.get("/get_trends/")
def get_trends(
    platform: str = Query("Twitter", description="Social media platform to filter trends"),
    query_limit: int = 50,
    time_period: str = Query("weekly", description="Retrieve trends within the specified range"),
    offset: int = 0
):
    try:
        #print("Getting Trends...")
        #print("Queries are: ", platform +  str(query_limit) + time_period)
        end_date = datetime.now()
        start_date = end_date - timedelta(days=get_post_range(time_period.lower()))
        #print(start_date, end_date)
        # Fetch trends using `get_trend_by_platform_date`
        trends = get_trends_by_platform_date(next(get_db()), start_date, end_date, platform.capitalize(),
                                             int(query_limit), offset)

        #print("Trends are", trends)
        # Process results into structured response
        trend_list = []
        for trend in trends:
            trend_dict = {
                "trend_id": trend[0],
                "trend_name": trend[2],
                "summary": trend[3],
                "opportunity": trend[4],
                "risk": trend[5],
                "sentiment": trend[6],
                "branding_strategy": trend[7],
                "created_at": trend[8],
                #"general_impact": trend[9],
                "categories": trend[9].split(",") if trend[9] else [],
                "safety_categories": trend[10].split(",") if trend[10] else [],
                "urls": trend[11].split(",") if trend[11] else []
            }
            trend_list.append(trend_dict)
        return trend_list
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
@app.get("get_twitter_trend_data")
def get_twitter_data(    query_limit: int = 50,
                               time_period: str = Query("daily", description="Retrieve trends within the specified range")):
    try:
        print("Getting Trends...")

        end_date = datetime.now()
        start_date = end_date - timedelta(days=get_post_range(time_period.lower()))
        trends = get_twitter_trend_data(next(get_db()), start_date, end_date, int(query_limit))
        if not trends:
            return []
        print("Trends are", trends)
        # Process results into structured response
        trend_list = []
        for trend in trends:
            trend_dict = {
                "trend_id": trend[0],
                "tweet_name": trend[1],
                "favourite_count": trend[2],
                "reply_count": trend[3],
                "retweet_count": trend[4],
                "tweet_language": trend[5],
                "tweet_creation_date": trend[6]
            }
            trend_list.append(trend_dict)
        return trend_list
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
@app.get("get_trend_categories")
def get_trend_categories(    query_limit: int = 50,
                         time_period: str = Query("daily", description="Retrieve trends within the specified range")):
    try:
        print("Getting Trends...")

        end_date = datetime.now()
        start_date = end_date - timedelta(days=get_post_range(time_period.lower()))
        trends = get_all_trend_categories(next(get_db()), start_date, end_date, int(query_limit))
        if not trends:
            return []
        print("Trends are", trends)
        # Process results into structured response
        trend_list = []
        for trend in trends:
            trend_dict = {
                "trend_id": trend[0],
                "categories": trend[1]
            }
            trend_list.append(trend_dict)
        return trend_list
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
@app.get("get_trend_safety_categories")
def get_trend_safety_categories(    query_limit: int = 50,
                             time_period: str = Query("daily", description="Retrieve trends within the specified range")):
    try:
        print("Getting Trends...")

        end_date = datetime.now()
        start_date = end_date - timedelta(days=get_post_range(time_period.lower()))
        trends = get_all_trend_safety_categories(next(get_db()), start_date, end_date, int(query_limit))
        if not trends:
            return []
        print("Trends are", trends)
        # Process results into structured response
        trend_list = []
        for trend in trends:
            trend_dict = {
                "trend_id": trend[0],
                "safety_categories": trend[1]
            }
            trend_list.append(trend_dict)
        return trend_list
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))




def get_post_range(time_period: str = Query("daily", description="Retrieve trends within the specified range")):
    # Define data range
    today = datetime.today()
    current_year = today.year
    current_month = today.month
    days_in_month = calendar.monthrange(current_year, current_month)[1]
    days_in_year = 366 if calendar.isleap(current_year) else 365
    time_ranges = {"daily":1, "weekly":7, "monthly":days_in_month, "yearly":days_in_year}
    posts_range = time_ranges[time_period.lower()] if time_period.lower() in time_ranges else 1
    return posts_range

def extract_trend_data(aiSummaryList):
    extracted_data = {
        "summary": "",
        "opportunities": "",
        "risks": "",
        "general_categories": [],
        "safety_categories": [],
        "sentiment": "",
        "branding_strategy": ""
    }

    for item in aiSummaryList:  # Directly iterate over JSON objects
        extracted_data["summary"] = item.get("Summary", extracted_data["summary"])
        extracted_data["opportunities"] = item.get("Opportunities", extracted_data["opportunities"])
        extracted_data["risks"] = item.get("Risks", extracted_data["risks"])
        extracted_data["general_categories"] = item.get("GeneralCategories", extracted_data["general_categories"])
        extracted_data["safety_categories"] = item.get("SafetyCategories", extracted_data["safety_categories"])
        extracted_data["sentiment"] = item.get("Sentiment", extracted_data["sentiment"])
        extracted_data["branding_strategy"] = item.get("GeneralBrandingStrategy", extracted_data["branding_strategy"])

    return extracted_data



def insert_twitter_data():
    global test_extraction, test_trends
    try:
        # Return data from scraping side
        #trends = twitter_api.get_trends(50)
        trends = test_trends
        for trend in trends["trends"]:
            # Summarising Top Trending Posts in the Trend
            aiPrompt = ""
            for post in trend["posts"]:
                aiPrompt += post["full_text"] + " "
            analyse_content = []
            analyse_content.append(aiPrompt)
            for media in trend["posts"]:
                analyse_content.append(media["entities"])
            #aiSummary = ai_model.generate_content_analysis(aiPrompt)
            aiSummary = test_extraction
            dict_Data = extract_trend_data(aiSummary)
            # Extract opportunity, risk, sentimanet and branding strategy from AI summary
            safetyCategories = dict_Data.get("safety_categories", [])
            generalCategories = dict_Data.get("general_categories", [])
            opportunity = dict_Data.get("opportunities", "")
            risk = dict_Data.get("risks", "")
            sentiment = dict_Data.get("sentiment", "")
            brandingStrategy = dict_Data.get("branding_strategy", "")
            summary = dict_Data.get("summary", "")

            # Insert trend into Database
            trend_id = insert_trending_content_summary(next(get_db()),
                                                       platform_id=1,
                                                       trend_name=trend["name"],
                                                       summary=summary,
                                                       opportunity=opportunity,
                                                       risk=risk,
                                                       sentiment=sentiment,
                                                       branding_strategy=brandingStrategy)
            if not trend_id:
                print("Failed to insert the trend.")
                return None
            insert_trend_url(next(get_db()), trend_id, trend["url"])
            for media in trend["posts"]:
                insert_trend_url(next(get_db()), trend_id, media["entities"])
            for category in generalCategories:
                id = get_category_id(next(get_db()),category)
                insert_trend_category(next(get_db()), trend_id, id if id else 15)
            for safety_category in safetyCategories:
                id = get_safety_category_id(next(get_db()),safety_category)
                insert_trend_safety_category(next(get_db()), trend_id, id if id else 14)
            # Insert posts for trend into database
            for post in trend["posts"]:
                insert_twitter_trend_data(
                    next(get_db()),
                    trend_id=trend_id,
                    tweet_name=trend["name"],
                    favourite_count=post["favorite_count"],
                    reply_count=post["reply_count"],
                    retweet_count=post["retweet_count"],
                    tweet_language=post["lang"])
            tweet_volume = trend["tweet_volume"]
            insert_twitter_post_volume(next(get_db()), trend_id,tweet_volume if tweet_volume else 0)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
#
# @app.post("/analyse_user_prompt/")
# async def analyse_prompt(request: PromptRequest):
#     """API endpoint to analyse content (for direct user input prompt)"""
#     try:
#         # Call the AI model to generate content analysis based on the user prompt
#         result = ai_model.generate_content_analysis(request.prompt)
#         return {"analysis": result}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))
#
# @app.post("/analyse_content/")
# async def analyse_content(request: ContentRequest):
#     """API endpoint to analyse content (for scraped or backend data)"""
#     try:
#         # Call the AI model to generate content analysis based on the scraped data
#         result = ai_model.generate_content_analysis(request.content)
#         return {"analysis": result}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))
#
# @app.post("/analyse/")
# async def analyse(request: ContentRequest = None, prompt_request: PromptRequest = None):
#     """Combine both endpoints into one"""
#     try:
#         # If content is passed (from scraping)
#         if request and request.content:
#             result = ai_model.generate_content_analysis(request.content)
#         # If prompt is passed (from user input)
#         elif prompt_request and prompt_request.prompt:
#             result = ai_model.generate_content_analysis(prompt_request.prompt)
#         else:
#             raise HTTPException(status_code=400, detail="Either content or prompt is required")
#
#         return {"analysis": result}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

# ---------------------------------------------------------------
# Scheduler Configuration
# ---------------------------------------------------------------
# Configure Scheduler for periodic database updates
# scheduler = BackgroundScheduler()
# update_times = [6, 12, 8, 23]
# for hour in update_times:
#     scheduler.add_job(update_database, 'cron', hour=hour)
# scheduler.start()

# ---------------------------------------------------------------
# ---------------------------------------------------------------


# start_date = datetime.now() - timedelta(days=10)
# print(start_date)
# end_date = datetime.now()
# trends = get_trends("Twitter",10,"weekly")
# print(trends)
# print(f"Raw database trends: {trends}")  # Debugging lin
# print(get_twitter_data(time_period="monthly"))
# start_date = datetime.now() - timedelta(days=30)
# end_date = datetime.now()
# print(get_trend_safety_categories(time_period="monthly"))

test_extraction = [{'Summary': "Early reactions to 'Captain America: Brave New World' suggest the movie is not meeting expectations. Initial feedback indicates potential issues with the film's quality. Further reviews are needed to assess the overall reception."}, {'Opportunities': " *   **Counter-Narrative Engagement:** Brands can create content that playfully contrasts the negative sentiment, offering a refreshing or humorous take. This can attract attention and position the brand as aware and responsive.\n*   **Niche Audience Targeting:** Brands aligned with fan communities who are critical of the movie can offer them exclusive content, merchandise, or experiences. This demonstrates understanding and builds loyalty.\n*   **Creative Content Integration:** Brands can cleverly incorporate the negative reviews into their marketing campaigns, using self-deprecating humor or ironic messaging to stand out and generate buzz.\n*   **Partnerships with Influencers:** Collaborate with film critics or pop culture commentators who share similar views to create sponsored content that analyzes the movie's shortcomings and offers alternative recommendations.\n*   **Capitalize on Remedial Hype:** If the movie does badly, but the characters are still popular, focus on the characters, rather than the film.", 'Risks': " *   **Alienating the Fan Base:** Directly criticizing or mocking the movie could backfire and alienate fans who are still excited about it, regardless of reviews. This is especially true for brands heavily reliant on Marvel's broader appeal.\n*   **Brand Dilution:** Associating with negativity, even in a humorous way, can dilute a brand's image, especially if it's known for positivity or family-friendly content.\n*   **Misinterpretation:** Sarcastic or ironic marketing can be misinterpreted, leading to negative backlash if the audience doesn't understand the intent.\n*   **Short-Term Gain, Long-Term Pain:** Capitalizing on negative sentiment might provide a temporary boost but could damage long-term relationships with Marvel or its parent company, Disney.\n*   **Reputational Damage:** If the criticism is perceived as mean-spirited or insensitive, it can damage the brand's reputation and lead to boycotts or negative PR."}, {'GeneralCategories': ['Entertainment'], 'SafetyCategories': ['Other']}, {'Sentiment': "Based on the statement, the general public sentiment towards 'Captain America: Brave New World' is likely to be negative. The statement expresses a lack of enthusiasm or disappointment, suggesting that the movie may not be well-received by audiences."}, {'GeneralBrandingStrategy': 'Brands should avoid direct association due to negative sentiment. Market areas focused on superhero entertainment or family entertainment could see a negative impact. Instead, focus on unrelated positive themes.'}]
test_trends = {
    "trends": [
        {
            "name": "#LIVPSG",
            "url": "http://twitter.com/search?q=%23LIVPSG",
            "promoted_content": None,
            "query": "%23LIVPSG",
            "tweet_volume": 70769,
            "posts": [
                {
                    "full_text": "Le Gif de l'année... #PSG #Paris #Mercato #transfert #football #Ligue1McDonalds #ChampionsLeague #PSGLIV #LIVPSG #Dembele #Liverpool",
                    "favorite_count": 1664,
                    "reply_count": 28,
                    "retweet_count": 208,
                    "lang": "fr",
                    "entities": [
                        "https://video.twimg.com/tweet_video/Gly_fDDWYAAi42i.mp4"
                    ]
                }
            ]
        },
        {
            "name": "Burkes",
            "url": "http://twitter.com/search?q=Burkes",
            "promoted_content": None,
            "query": "Burkes",
            "tweet_volume": 12345,
            "posts": [
                {
                    "full_text": "The Burkes are in Washington lads 😂😂😂😂😂",
                    "favorite_count": 150,
                    "reply_count": 4,
                    "retweet_count": 16,
                    "lang": "en",
                    "entities": [
                        "https://video.twimg.com/tweet_video/GlyKhH6X0AAlmU3.mp4"
                    ]
                }
            ]
        }
    ]
}
insert_twitter_data()