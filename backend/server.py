import sys, os, json, uvicorn, calendar
from pprint import pprint
from typing import List
from fastapi import FastAPI, HTTPException, Query, Depends
from localStoragePy import localStoragePy
from pydantic import BaseModel
<<<<<<< HEAD
from pydantic.dataclasses import dataclass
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
=======
from fastapi.middleware.cors import CORSMiddleware

# Add the path to the large_language_models module
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'large_language_models')))
# Import AIModel class
import text_analysis                                        # VSCode

# Add the path to the Scraping module
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'scraping')))
# Import twitter API
# from scraping.twitter import TwitterAPI                   # IntelliJ    
from twitter import TwitterAPI                              # VSCode
>>>>>>> testing

# ---------------------------------------------------------------
# Server Configuration
# ---------------------------------------------------------------
app = FastAPI()
<<<<<<< HEAD
local_storage = localStoragePy("TrendSense", "json")
=======
# Allow frontend to communicate with backend

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Allow only frontend origin
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)
>>>>>>> testing

# Initialize AI Model and Twitter API
ai_model = text_analysis.AIModel()

origins = ["http://localhost:5175", "*"]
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
        safety_category_filter:str = None,
        db: Session = Depends(get_db)
):
    try:
        end_date = datetime.now()
        start_date = end_date - timedelta(days=get_post_range(time_period.lower()))
        trends = get_trends_by_platform_date(db, start_date, end_date, platform,
                                             int(query_limit), offset,category_filter,safety_category_filter)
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
                     ,db: Session = Depends(get_db)):
    try:
        #print("Getting Trends...")

        end_date = datetime.now()
        start_date = end_date - timedelta(days=get_post_range(time_period.lower()))
        trends = get_twitter_trend_data(db, start_date, end_date, int(query_limit))
        if not trends:
            return []
        #print("Trends are", trends)
        # Process results into structured response
        trend_list = []
        for trend in trends:
            trend_post_volume = get_tweet_volume_by_trend_id(db, trend[0])
            trend_dict = {
                "trend_id": trend[0],
                "tweet_name": trend[1],
                "favourite_count": trend[2],
                "reply_count": trend[3],
                "retweet_count": trend[4],
                "tweet_language": trend[5],
                "tweet_creation_date": trend[6],
                "tweet_post_volume": trend_post_volume,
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

@app.get("/get_trend_categories")
def get_trend_categories(query_limit: int = 50,
                         time_period: str = Query("daily", description="Retrieve trends within the specified range"),
                         platform_name: str = "Twitter",
                         db: Session = Depends(get_db)):
    try:
        #print("Getting Trends...")

        end_date = datetime.now()
        start_date = end_date - timedelta(days=get_post_range(time_period.lower()))
        trends = get_all_trend_categories(db, start_date, end_date, platform_name,int(query_limit))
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


@app.get("/get_trend_safety_categories")
def get_trend_safety_categories(query_limit: int = 50,
                                time_period: str = Query("daily",
                                                         description="Retrieve trends within the specified range"),
                                platform_name: str = "Twitter",
                                db: Session = Depends(get_db)):
    try:
        #print("Getting Trends...")
        end_date = datetime.now()
        start_date = end_date - timedelta(days=get_post_range(time_period.lower()))
        trends = get_all_trend_safety_categories(db, start_date, end_date, platform_name,int(query_limit))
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
def get_trend(trend_id: int = 1,db: Session = Depends(get_db)):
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


def extract_trend_data(aiSummaryList):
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

    for item in aiSummaryList:  # Directly iterate over JSON objects
        pprint(item)
        extracted_data["name"] = item.get("Name", extracted_data["name"])
        extracted_data["summary"] = item.get("Summary", extracted_data["summary"])
        extracted_data["opportunities"] = item.get("Opportunities", extracted_data["opportunities"])
        extracted_data["risks"] = item.get("Risks", extracted_data["risks"])
        extracted_data["general_categories"] = item.get("GeneralCategories", extracted_data["general_categories"])
        extracted_data["safety_categories"] = item.get("SafetyCategories", extracted_data["safety_categories"])
        extracted_data["sentiment"] = item.get("Sentiment", extracted_data["sentiment"])
        extracted_data["branding_strategy"] = item.get("GeneralBrandingStrategy", extracted_data["branding_strategy"])

    return extracted_data


def insert_twitter_data(trend_limit: int = 5, tweet_limit: int = 12, media_limit: int = 2):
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

            trendId, safetyCategories, generalCategories = generate_insert_ai_summary(analyse_content, 1, name=trend["name"])

            if not trendId:
                print("Failed to insert the trend.")
                continue
            insert_trend_url(next(get_db()), trendId, trend["url"])
            for category in generalCategories:
                id = get_category_id(next(get_db()), category)
                insert_trend_category(next(get_db()), trendId, id)
            for safety_category in safetyCategories:
                id = get_safety_category_id(next(get_db()), safety_category)
                with get_db_session as db:
                    insert_trend_safety_category(next(get_db()), trendId, id)
            # Insert posts for trend into database
            for post in trend["posts"]:
                insert_twitter_trend_data(
                    next(get_db()),
                    trend_id=trendId,
                    tweet_name=trend["name"],
                    favourite_count=post["favorite_count"],
                    reply_count=post["reply_count"],
                    retweet_count=post["retweet_count"],
                    tweet_language=post["lang"])
            tweet_volume = trend["tweet_volume"]
            insert_twitter_post_volume(next(get_db()), trendId, tweet_volume if tweet_volume else 0)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def insert_youtube_data(limit: int = 15):
    try:
        yt_api = YouTubeAPI()
        yt_api.get_trend_video_ids(limit)
        yt_api.download_trending_videos_data()
        for videoId in yt_api.trending_video_ids:
            video = yt_api.get_video_data(videoId)
            # 1-hour video limit
            if video["length_secs"] > 3600:
                print("Skipped video, too long (>1hr)")
                continue
            prompts = [video["keywords"], video["url"]]
            trendId, safetyCategories, generalCategories = generate_insert_ai_summary(prompt=prompts, platform=2)
            if not trendId:
                print("Failed to insert the trend.")
                continue
            insert_trend_url(next(get_db()), trendId, video["url"])
            for gen_category in generalCategories:
                gen_id = get_category_id(next(get_db()), gen_category)
                if not gen_id:
                    continue
                insert_trend_category(next(get_db()), trendId, gen_id)
            for safety_category in safetyCategories:
                saf_id = get_safety_category_id(next(get_db()), safety_category)
                if not saf_id:
                    continue
                insert_trend_safety_category(next(get_db()), trendId, saf_id)
            insert_youtube_trend_data(next(get_db()),
                                      trend_id=trendId,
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
            trendId, safetyCategories, generalCategories = generate_insert_ai_summary(prompt=prompts, platform=3)
            if not trendId:
                print("Failed to insert the trend.")
                continue
            for category in generalCategories:
                id = get_category_id(next(get_db()), category)
                insert_trend_category(next(get_db()), trendId, id)
            for safety_category in safetyCategories:
                id = get_safety_category_id(next(get_db()), safety_category)
                insert_trend_safety_category(next(get_db()), trendId, id)
            insert_trend_url(next(get_db()), trendId, video["url"])
            insert_tiktok_comments(next(get_db()), trendId, video["comments"])
            insert_tiktok_trend_data(next(get_db()),
                               trend_id=trendId,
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


def generate_insert_ai_summary(prompt, platform, name: str):
    aiSummary = ai_model.generate_content_analysis(prompt)
    dict_Data = extract_trend_data(aiSummary)
    trend_name = dict_Data.get("name", "")
    if platform == 1:
        trend_name = name
    safetyCategories = dict_Data.get("safety_categories", [])
    generalCategories = dict_Data.get("general_categories", [])
    opportunity = dict_Data.get("opportunities", "")
    risk = dict_Data.get("risks", "")
    sentiment = dict_Data.get("sentiment", "")
    brandingStrategy = dict_Data.get("branding_strategy", "")
    summary = dict_Data.get("summary", "")
    trend_id = insert_trending_content_summary(next(get_db()),
                                               platform_id=platform,
                                               trend_name=trend_name,
                                               summary=summary,
                                               opportunity=opportunity,
                                               risk=risk,
                                               sentiment=sentiment,
                                               branding_strategy=brandingStrategy)
    return trend_id, safetyCategories, generalCategories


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
