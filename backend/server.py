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
#sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', "scraping")))
#from large_language_models import text_analysis           # IntelliJ)
import text_analysis                                        # VSCode
# from scraping.twitter import TwitterAPI                   # IntelliJ
# from twitter import TwitterAPI                              # VSCode

# ---------------------------------------------------------------
# Server Configuration
# ---------------------------------------------------------------
app = FastAPI()

# Initialize AI Model and Twitter API
ai_model = text_analysis.AIModel()
# twitter_api = TwitterAPI()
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
    query_limit: int = 10,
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
        trends = get_trend_by_platform_date(next(get_db()), start_date, end_date, platform.capitalize(), int(query_limit), offset)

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
                "categories": trend[9].split(",") if trend[9] else [],
                "safety_categories": trend[10].split(",") if trend[10] else [],
                "urls": trend[11].split(",") if trend[11] else []
            }
            trend_list.append(trend_dict)
        # for trend in trends:
        #     platform_name = trend["platform_name"].lower()  # Use platform name as key
        #     if platform_name not in structured_data:
        #         structured_data[platform_name] = []  # Initialize list if not exists
        #
        #     trend_entry = {
        #         "trend": trend["summary"],
        #         "url": trend["content_link"],
        #         "sentiment": trend["sentiment"],
        #         "opportunity": trend["opportunity"],
        #         "risk": trend["risk"],
        #         "branding_strategy": trend["branding_strategy"],
        #         # TODO: Add Statistics that gets from the posts with associated trendID
        #         # "statistics": {
        #         #     "tweet_volume": trend.get("tweet_volume"),
        #         #     "favorite_count": trend.get("favourite_count", 0),
        #         #     "reply_count": trend.get("reply_count", 0),
        #         #     "retweet_count": trend.get("retweet_count", 0),
        #         #     "lang": trend.get("lang", "en")
        #         # },
        #         "postDate": trend["created_at"].isoformat() if isinstance(trend["created_at"], datetime) else str(trend["created_at"])
        #     }
        #     structured_data[platform_name].append(trend_entry)
        # Save the structured data to a file
        with open("structured_data.json", "w") as json_file:
            json.dump(trend_list, json_file, indent=4)
        return trend_list
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
@app.get("get_twitter_trend_data")
def get_twitter_data(    query_limit: int = 10,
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
def get_trend_categories(    query_limit: int = 10,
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
def get_trend_safety_categories(    query_limit: int = 10,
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
# TODO needs to be updated to new format
# @app.get("update_database/")
# def update_database():
#     try:
#         # Return data from scraping side
#         trends = twitter_api.get_trends(1)
#         for trend in trends["trends"]:
#             # Summarising Top Trending Posts in the Trend
#             aiPrompt = ""
#             for post in trend["posts"]:
#                 aiPrompt += post["full_text"] + " "
#             aiSummary = ai_model.generate_content_analysis(aiPrompt)
#
#             # Extract opportunity, risk, sentimanet and branding strategy from AI summary
#             safetyCategory = aiSummary.split("SafetyCategory")[1].strip() if "SafetyCategory" in aiSummary else ""
#             generalImpact = aiSummary.split("GeneralImpact")[1].strip() if "Impact" in aiSummary else ""
#             opportunity = aiSummary.split("Opportunities")[1].strip() if "Opportunities" in aiSummary else ""
#             risk = aiSummary.split("Risks")[1].strip() if "Risks" in aiSummary else ""
#             sentiment = aiSummary.split("Sentiment")[1].strip() if "Sentiment" in aiSummary else ""
#             brandingStrategy = aiSummary.split("GeneralBrandingStrategy")[1].strip() if "GeneralBrandingStrategy" in aiSummary else ""
#             aiSummary = aiSummary.split("Summary")[0].strip() if "Summary" in aiSummary else aiSummary
#
#             # Insert trend into Database
#             trend_id = insert_trending_content_summary(next(get_db()),
#                                                        1,
#                                                        trend["name"],
#                                                        aiSummary,
#                                                        opportunity,
#                                                        risk,
#                                                        sentiment,
#                                                        brandingStrategy,
#                                                        trend["url"])
#             if not trend_id:
#                 print("Failed to insert the trend.")
#                 return None
#             # Insert posts for trend into database
#             for post in trend["posts"]:
#                 insert_twitter_trend_data(
#                     next(get_db()),
#                     trend_id,
#                     post["full_text"],
#                     post["favorite_count"],
#                     post["reply_count"],
#                     post["retweet_count"],
#                     post["lang"])
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))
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