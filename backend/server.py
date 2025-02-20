import sys, os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Add the path to the large_language_models module
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'large_language_models')))
# Import AIModel class
import text_analysis 

# Add the path to the Scraping module
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'scraping')))
# Import twitter API
from twitter import TwitterAPI

# Initialize FastAPI app
app = FastAPI()

# Load AI model instance with default parameters
ai_model = text_analysis.AIModel() 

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

# Test the API
print(read_root())
content_1 = "Kendrick Lamar and the whole Super Bowl stadium screaming 'A Minor'"
print(analyse_prompt(content_1))