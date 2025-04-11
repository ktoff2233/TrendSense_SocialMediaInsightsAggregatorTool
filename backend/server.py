import sys, os, json, calendar
from pprint import pprint
from typing import List
from fastapi import FastAPI, HTTPException, Query, Depends
from localStoragePy import localStoragePy
from pydantic import BaseModel
from apscheduler.schedulers.background import BackgroundScheduler
from fastapi.middleware.cors import CORSMiddleware

# Add paths to necessary modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', "backend")))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', "large_language_models")))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', "scraping")))

from database import *
import text_analysis, chatbot
from twitter import TwitterAPI
from youtube import YouTubeAPI
from tiktok import TikTokAPI

# ---------------------------------------------------------------
# Server Configuration
# ---------------------------------------------------------------
app = FastAPI()
local_storage = localStoragePy("TrendSense", "json")

# Initialize AI Model and Twitter API
ai_model = text_analysis.AIModel()

origins = ["http://localhost:5173", "http://localhost:5175", "*"]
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


@app.get("/init_chat")
def init_chatbot():
    """Create and clear an entry for the chat history"""
    local_storage.setItem("chat_history", "[]")
    return {"message": "Chat session created!"}


@app.get("/chat")
def chat(msg: List[str] = Query(...)):
    """Send a message to the chatbot and recieve a response, storing history in local storage"""
    ai_chat = chatbot.Chatbot()
    history = local_storage.getItem("chat_history")
    if history is None:
        history = "[]"
    ai_chat.model._curated_history = json.loads(history)
    ai_response = ai_chat.chat(msg)
    # print("AI response:", ai_response)

    local_storage.setItem("chat_history", json.dumps(ai_chat.model._curated_history, default=lambda x: x.__dict__))
    return {"response": ai_response}


@app.get("/get_trends/")
def get_trends(
        platform: str = Query("Twitter", description="Social media platform to filter trends"),
        query_limit: int = 30,
        time_period: str = Query("weekly", description="Retrieve trends within the specified range"),
        offset: int = 0,
        category_filter: str = None,
        safety_category_filter: str = None,
        db: Session = Depends(get_db)
):
    try:
        end_date = datetime.now()
        start_date = end_date - timedelta(days=get_post_range(time_period.lower()))
        trends = get_trends_by_platform_date(db, start_date, end_date, platform,
                                             int(query_limit), offset, category_filter, safety_category_filter)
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
        return trend_list
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/get_twitter_trend_data")
def get_twitter_data(query_limit: int = 50,
                     time_period: str = Query("daily", description="Retrieve trends within the specified range")
                     , db: Session = Depends(get_db)):
    try:
        #print("Getting Trends...")

        end_date = datetime.now()
        start_date = end_date - timedelta(days=get_post_range(time_period.lower()))
        trends = get_twitter_trend_data(db, start_date, end_date, int(query_limit))
        if not trends:
            return []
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
                "tweet_creation_date": trend[6],
            }
            trend_list.append(trend_dict)
        return trend_list
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/get_youtube_trend_data")
def get_youtube_data(query_limit: int = 50,
                     time_period: str = Query("daily", description="Retrieve trends within the specified range")):
    try:
        #print("Getting Trends...")

        end_date = datetime.now()
        start_date = end_date - timedelta(days=get_post_range(time_period.lower()))
        trends = get_youtube_trend_data(next(get_db()), start_date, end_date, int(query_limit))
        if not trends:
            return []
        #print("Trends are", trends)
        # Process results into structured response
        trend_list = []
        for trend in trends:
            trend_dict = {
                "video_title": trend[0],
                "like_count": trend[2],
                "comment_count": trend[3],
                "view_count": trend[4],
                "length_secs": trend[6],
            }
            trend_list.append(trend_dict)
        return trend_list
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/get_tiktok_trend_data")
def get_tiktok_data(query_limit: int = 50,
                    time_period: str = Query("daily", description="Retrieve trends within the specified range")):
    try:
        #print("Getting Trends...")

        end_date = datetime.now()
        start_date = end_date - timedelta(days=get_post_range(time_period.lower()))
        trends = get_tiktok_video_data(next(get_db()), start_date, end_date, int(query_limit))
        if not trends:
            return []
        #print("Trends are", trends)
        # Process results into structured response
        trend_list = []
        for trend in trends:
            trend_dict = {
                "author": trend[0],
                "play_count": trend[3],
                "like_count": trend[4],
                "comment_count": trend[5],
            }
            trend_list.append(trend_dict)
        return trend_list
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/get_trend_by_categories")
def get_trend_categories(query_limit: int = 50,
                         time_period: str = Query("daily", description="Retrieve trends within the specified range"),
                         platform_name: str = "Twitter",
                         db: Session = Depends(get_db)):
    try:
        #print("Getting Trends...")

        end_date = datetime.now()
        start_date = end_date - timedelta(days=get_post_range(time_period.lower()))
        trends = get_all_trend_categories(db, start_date, end_date, platform_name, int(query_limit))
        if not trends:
            return []
        #print("Trends are", trends)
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


@app.get("/get_trend_by_safety_categories")
def get_trend_safety_categories(query_limit: int = 50,
                                time_period: str = Query("daily",
                                                         description="Retrieve trends within the specified range"),
                                platform_name: str = "Twitter",
                                db: Session = Depends(get_db)):
    try:
        #print("Getting Trends...")
        end_date = datetime.now()
        start_date = end_date - timedelta(days=get_post_range(time_period.lower()))
        trends = get_all_trend_safety_categories(db, start_date, end_date, platform_name, int(query_limit))
        if not trends:
            return []
        #print("Trends are", trends)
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


@app.get("/get_trend_data_by_id")
def get_trend(trend_id: int = 1, db: Session = Depends(get_db)):
    try:
        trend = get_trend_by_id(db, trend_id)
        if trend:
            trend_dict = {
                "trend_id": trend[0],
                "trend_name": trend[2],
                "summary": trend[3],
                "opportunity": trend[4],
                "risk": trend[5],
                "sentiment": trend[6],
                "branding_strategy": trend[7],
                "created_at": trend[8],
                "categories": trend[9] if trend[9] else [],
                "safety_categories": trend[10] if trend[10] else [],
                "urls": trend[11] if trend[11] else []
            }
        else:
            trend_dict = {}
        return trend_dict
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def get_post_range(time_period: str = Query("daily", description="Retrieve trends within the specified range")):
    # Define data range
    today = datetime.today()
    current_year = today.year
    current_month = today.month
    days_in_month = calendar.monthrange(current_year, current_month)[1]
    days_in_year = 366 if calendar.isleap(current_year) else 365
    time_ranges = {"daily": 1, "weekly": 7, "monthly": days_in_month, "yearly": days_in_year}
    posts_range = time_ranges[time_period.lower()] if time_period.lower() in time_ranges else 1
    return posts_range


def extract_trend_data(ai_responses):
    extracted_data = {
        "name": "",
        "summary": "",
        "opportunities": "",
        "risks": "",
        "general_categories": [],
        "safety_categories": [],
        "sentiment": "",
        "branding_strategy": ""
    }

    for response in ai_responses:  # Directly iterate over JSON objects
        pprint(response)
        extracted_data["name"] = response.get("Name", extracted_data["name"])
        extracted_data["summary"] = response.get("Summary", extracted_data["summary"])
        extracted_data["opportunities"] = response.get("Opportunities", extracted_data["opportunities"])
        extracted_data["risks"] = response.get("Risks", extracted_data["risks"])
        extracted_data["general_categories"] = response.get("GeneralCategories", extracted_data["general_categories"])
        extracted_data["safety_categories"] = response.get("SafetyCategories", extracted_data["safety_categories"])
        extracted_data["sentiment"] = response.get("Sentiment", extracted_data["sentiment"])
        extracted_data["branding_strategy"] = response.get("GeneralBrandingStrategy", extracted_data["branding_strategy"])

    return extracted_data


def insert_categories(trend_id: int, safety_categories: list, general_categories: list) -> None:
    """
    Insert given safety and general categories into the database
    :param trend_id: Trend ID
    :param safety_categories: Safety Categories
    :param general_categories: General Categories
    :return: None
    """
    for gen_category in general_categories:
        gen_cat_id = get_category_id(next(get_db()), gen_category)
        with get_db_session() as db:
            insert_trend_category(db, trend_id, gen_cat_id)
    for safety_category in safety_categories:
        safe_cat_id = get_safety_category_id(next(get_db()), safety_category)
        with get_db_session() as db:
            insert_trend_safety_category(db, trend_id, safe_cat_id)


def insert_twitter_data(trend_limit: int = 5, tweet_limit: int = 12, media_limit: int = 2) -> None:
    try:
        twitter_api = TwitterAPI()
        # Return data from scraping side
        trends = twitter_api.get_trends(trend_limit, tweet_limit)
        for trend in trends["trends"]:
            # Summarising Top Trending Posts in the Trend
            analyse_content = []
            for post in trend["posts"]:
                analyse_content.append(post["full_text"])
                limit = media_limit
                for entity in post["entities"]:
                    if limit == 0: break
                    limit -= 1
                    analyse_content.append(entity)

            trend_id, safety_categories, general_categories = generate_and_insert_ai_summary(
                analyse_content, platform_id=1, name=trend["name"])

            if not trend_id:
                print("Failed to insert the trend.")
                continue
            insert_trend_url(next(get_db()), trend_id, trend["url"])
            insert_categories(trend_id, safety_categories, general_categories)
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
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def insert_youtube_data(limit: int = 15):
    try:
        yt_api = YouTubeAPI()
        yt_api.get_trend_video_ids(limit)
        yt_api.download_trending_videos_data()
        for videoId in yt_api.trending_video_ids:
            video = yt_api.get_video_data(videoId)
            # 30 mins video limit
            if video["length_secs"] > 1800:
                print("Skipped video, too long (> 30 mins)")
                continue
            prompts = [video["keywords"], video["url"]]
            trend_id, safety_categories, general_categories = generate_and_insert_ai_summary(prompt=prompts,
                                                                                             platform_id=2)
            if not trend_id:
                print("Failed to insert the trend.")
                continue
            insert_trend_url(next(get_db()), trend_id, video["url"])
            insert_categories(trend_id, safety_categories, general_categories)
            insert_youtube_trend_data(next(get_db()),
                                      trend_id=trend_id,
                                      title=video["title"],
                                      author=video["author"],
                                      like_count=video["like_count"],
                                      comment_count=video["comment_count"],
                                      view_count=video["view_count"],
                                      published_date=video["published_date"],
                                      length_secs=video["length_secs"],
                                      thumbnail_url=video["thumbnail_url"],
                                      description=video["description"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def insert_tiktok_data():
    try:
        tiktok = TikTokAPI()
        tiktok.get_trending_videos(region="US")
        for video in tiktok.videos_data:
            tiktok.add_comments(vid_id=video["id"], count=30)
            pprint(video)
            prompts = [video["desc"], video["url"], video["comments"]]
            trend_id, safety_categories, general_categories = generate_and_insert_ai_summary(prompt=prompts,
                                                                                             platform_id=3)
            if not trend_id:
                print("Failed to insert the trend.")
                continue
            insert_trend_url(next(get_db()), trend_id, video["url"])
            insert_categories(trend_id, safety_categories, general_categories)
            insert_tiktok_comments(next(get_db()), trend_id, video["comments"])
            insert_tiktok_trend_data(next(get_db()),
                                     trend_id=trend_id,
                                     author=video["author"],
                                     author_bio=video["author_bio"],
                                     author_region=video["author_region"],
                                     date=video["date"],
                                     desc=video["desc"],
                                     lang=video["lang"],
                                     play_count=video["play_count"],
                                     like_count=video["like_count"],
                                     comment_count=video["comment_count"]
                                     )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def generate_and_insert_ai_summary(prompt: list, platform_id: int, name: str = ""):
    """
    Generates AI summary given prompt list and inserts it to database
    :param prompt: Prompt list
    :param platform_id: Platform ID
    :param name: Optional trend name to replace AI generated trend name
    :return: trend_id, safety_categories, general_categories
    """
    responses = ai_model.generate_content_analysis(prompt)
    data = extract_trend_data(responses)
    trend_name = data.get("name", "")
    if name != "":
        trend_name = name
    safety_categories = data.get("safety_categories", [])
    general_categories = data.get("general_categories", [])
    opportunity = data.get("opportunities", "")
    risk = data.get("risks", "")
    sentiment = data.get("sentiment", "")
    branding_strategy = data.get("branding_strategy", "")
    summary = data.get("summary", "")
    trend_id = insert_trending_content_summary(next(get_db()),
                                               platform_id=platform_id,
                                               trend_name=trend_name,
                                               summary=summary,
                                               opportunity=opportunity,
                                               risk=risk,
                                               sentiment=sentiment,
                                               branding_strategy=branding_strategy)
    return trend_id, safety_categories, general_categories

# ---------------------------------------------------------------
# Scheduler Configuration
# ---------------------------------------------------------------
# Configure Scheduler for periodic database updates
# scheduler = BackgroundScheduler()
# update_times = [6, 8, 12, 23]
# for hour in update_times:
#     scheduler.add_job(insert_youtube_data, 'cron', hour=hour)
#     scheduler.add_job(insert_twitter_data, 'cron', hour=hour)
#     scheduler.add_job(insert_tiktok_data, 'cron', hour=hour)
# scheduler.start()

# ---------------------------------------------------------------
# ---------------------------------------------------------------
# start_date = datetime.now() - timedelta(days=10)
# print(start_date)
# end_date = datetime.now()
# trends = get_trends("Twitter",10,"weekly")
# print(trends)
# print(f"Raw database trends: {trends}")  # Debugging lin
# # print(get_twitter_data(time_period="monthly"))
# start_date = datetime.now() - timedelta(days=30)
# end_date = datetime.now()
# print(get_trend_safety_categories(time_period="monthly"))
