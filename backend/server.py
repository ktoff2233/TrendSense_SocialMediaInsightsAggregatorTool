import sys, os, json
from datetime import datetime
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
import mysql.connector
from apscheduler.schedulers.background import BackgroundScheduler

# Add paths to necessary modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', "large_language_models")))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', "scraping")))
# from large_language_models import text_analysis           # IntelliJ
import text_analysis                                        # VSCode
# from scraping.twitter import TwitterAPI                   # IntelliJ    
from twitter import TwitterAPI                              # VSCode

#---------------------------------------------------------------
# Server Configuration
#---------------------------------------------------------------
app = FastAPI()

# Initialize AI Model and Twitter API
ai_model = text_analysis.AIModel() 
twitter_api = TwitterAPI()

#---------------------------------------------------------------
# Request Body Models
#---------------------------------------------------------------
class PromptRequest(BaseModel):
    """Define request body models for the API"""
    prompt: str  # User input prompt for analysis
class ContentRequest(BaseModel):
    content: str  # Content that might be scraped or passed directly

#---------------------------------------------------------------
# API Endpoints: 
#---------------------------------------------------------------
@app.get("/")
def read_root():
    """Root endpoint for the API"""
    return {"message": "Welcome to the AI Analysis API!"}

@app.get("/get_trends/")
def get_trends(platform: str = Query(None, description="Optional social media platform to filter trends")):
    try:
        conn = get_DB_connection()
        cursor = conn.cursor(dictionary=True)

        query = """
        SELECT t.*, p.platform_name
        FROM Trends t
        LEFT JOIN Platforms p ON t.platform_id = p.platform_id
        """
        params = ()
        if platform:
            query += " WHERE p.platform_name = %s"
            params = (platform,)
        query += " ORDER BY t.created_at DESC;"

        cursor.execute(query, params)
        results = cursor.fetchall()
        
        structured_data = {}
        for trend in results:
            platform_name = trend["platform_name"].lower()  # Use platform name as key
            if platform_name not in structured_data:
                structured_data[platform_name] = []  # Initialize list if not exists
        
            trend_entry = {
                "trend": trend["summary"],
                "url": trend["content_link"],
                "sentiment": trend["sentiment"],
                "opportunity": trend["opportunity"],
                "risk": trend["risk"],
                "branding_strategy": trend["branding_strategy"],
                # TODO: Add Statistics that gets from the posts with associated trendID
                # "statistics": {
                #     "tweet_volume": trend.get("tweet_volume"),
                #     "favorite_count": trend.get("favourite_count", 0),
                #     "reply_count": trend.get("reply_count", 0),
                #     "retweet_count": trend.get("retweet_count", 0),
                #     "lang": trend.get("lang", "en")
                # },
                "postDate": trend["created_at"].isoformat() if isinstance(trend["created_at"], datetime) else str(trend["created_at"])
            }

            structured_data[platform_name].append(trend_entry)
            conn.close()

        # Save the structured data to a file
        with open("structured_data2.json", "w") as json_file:
            json.dump(structured_data, json_file, indent=4)

        return json.dumps(structured_data, indent=4)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyse_user_prompt/")
async def analyse_prompt(request: PromptRequest):
    """API endpoint to analyse content (for direct user input prompt)"""
    try:
        # Call the AI model to generate content analysis based on the user prompt
        result = ai_model.generate_content_analysis(request.prompt)
        return {"analysis": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyse_content/")
async def analyse_content(request: ContentRequest):
    """API endpoint to analyse content (for scraped or backend data)"""
    try:
        # Call the AI model to generate content analysis based on the scraped data
        result = ai_model.generate_content_analysis(request.content)
        return {"analysis": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyse/")
async def analyse(request: ContentRequest = None, prompt_request: PromptRequest = None):
    """Combine both endpoints into one"""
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

#---------------------------------------------------------------
# Database Functions
#---------------------------------------------------------------
def get_DB_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root", 
        password="password",
        database="my_database"
    )

def update_database():
    print("Updating Database...")
    updateDatabaseTwitterData()
    # TODO: updateDatabaseYouTubeData()
    print("Database Updated!")

def updateDatabaseTwitterData():
    try:
        conn = get_DB_connection()
        cursor = conn.cursor(dictionary=True)

        # Return data from scraping side
        trends = twitter_api.get_trends(1)
        for trend in trends["trends"]:
            # Summarising Top Trending Posts in the Trend
            aiPrompt = ""
            for post in trend["posts"]:
                aiPrompt += post["full_text"] + " "
            aiSummary = ai_model.generate_content_analysis(aiPrompt)
            
            # Extract opportunity, risk, sentimanet and branding strategy from AI summary
            safetyCategory = aiSummary.split("SafetyCategory")[1].strip() if "SafetyCategory" in aiSummary else ""
            generalImpact = aiSummary.split("GeneralImpact")[1].strip() if "Impact" in aiSummary else ""
            opportunity = aiSummary.split("Opportunities")[1].strip() if "Opportunities" in aiSummary else ""
            risk = aiSummary.split("Risks")[1].strip() if "Risks" in aiSummary else ""
            sentiment = aiSummary.split("Sentiment")[1].strip() if "Sentiment" in aiSummary else ""
            brandingStrategy = aiSummary.split("GeneralBrandingStrategy")[1].strip() if "GeneralBrandingStrategy" in aiSummary else ""
            aiSummary = aiSummary.split("Summary")[0].strip() if "Summary" in aiSummary else aiSummary
            # Insert trend into Database
            query = """
            INSERT INTO Trends (platform_id, summary, opportunity, risk, sentiment, branding_strategy, content_link, created_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s, NOW());
            """
            cursor.execute(query, (1, aiSummary, opportunity, risk, sentiment, brandingStrategy, trend["url"]))

            # Get the last inserted trend ID
            trend_id = cursor.lastrowid
            # Insert posts for trend into database
            for post in trend["posts"]:
                query = """
                INSERT INTO twittertrenddata (trend_id, tweet_name, tweet_volume, favourite_count, reply_count, retweet_count, lang)
                VALUES (%s, %s, %s, %s, %s, %s, %s);
                """
                cursor.execute(query, (trend_id, post["full_text"], trend["tweet_volume"], post["favorite_count"], post["reply_count"], post["retweet_count"], post["lang"]))
            conn.commit()
        conn.close()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

#---------------------------------------------------------------
# Scheduler Configuration
#---------------------------------------------------------------
# Configure Scheduler for periodic database updates
# scheduler = BackgroundScheduler()
# update_times = [6, 12, 8, 23]
# for hour in update_times:
#     scheduler.add_job(update_database, 'cron', hour=hour)
# scheduler.start()

#---------------------------------------------------------------
#---------------------------------------------------------------