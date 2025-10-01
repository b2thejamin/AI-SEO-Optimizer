"""
AI SEO Optimizer - FastAPI Application
Main application file handling routes and business logic.
"""

from fastapi import FastAPI, Request, Form, File, UploadFile
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os
from datetime import datetime
from pathlib import Path

# Import services
from services.youtube_service import fetch_youtube_trends
from services.trends_service import fetch_google_trends
from services.openai_service import generate_seo_content
from services.file_service import create_seo_package

# Try to import config, provide defaults if not available
try:
    import config
    OPENAI_API_KEY = config.OPENAI_API_KEY
    YOUTUBE_API_KEY = config.YOUTUBE_API_KEY
    APP_TITLE = config.APP_TITLE
    APP_DESCRIPTION = config.APP_DESCRIPTION
except ImportError:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY", "")
    APP_TITLE = "AI SEO Optimizer"
    APP_DESCRIPTION = "Generate optimized video titles, descriptions, and keywords using AI"

app = FastAPI(title=APP_TITLE, description=APP_DESCRIPTION)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Setup templates
templates = Jinja2Templates(directory="templates")

# Create temp directory for downloads
TEMP_DIR = Path("/tmp/seo_downloads")
TEMP_DIR.mkdir(exist_ok=True)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Render the home page."""
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/generate", response_class=HTMLResponse)
async def generate_seo(
    request: Request,
    video_title: str = Form(None),
    transcript_file: UploadFile = File(None)
):
    """
    Generate SEO content based on video title or transcript.
    
    Args:
        video_title: User-provided video title
        transcript_file: Uploaded transcript file
    
    Returns:
        HTML response with generated SEO content
    """
    try:
        # Get transcript content if uploaded
        transcript_content = ""
        if transcript_file and transcript_file.filename:
            content = await transcript_file.read()
            transcript_content = content.decode('utf-8')
        
        # Use video title if provided, otherwise extract from transcript
        if not video_title and transcript_content:
            video_title = transcript_content[:100] + "..."
        
        if not video_title:
            return templates.TemplateResponse(
                "index.html",
                {
                    "request": request,
                    "error": "Please provide a video title or upload a transcript."
                }
            )
        
        # Fetch trending keywords from YouTube
        youtube_keywords = []
        if YOUTUBE_API_KEY and YOUTUBE_API_KEY != "your-youtube-api-key-here":
            youtube_keywords = fetch_youtube_trends(video_title, YOUTUBE_API_KEY)
        
        # Fetch trending keywords from Google Trends
        google_trends_keywords = fetch_google_trends(video_title)
        
        # Combine all keywords
        all_keywords = list(set(youtube_keywords + google_trends_keywords))
        
        # Generate SEO content using OpenAI
        if not OPENAI_API_KEY or OPENAI_API_KEY == "your-openai-api-key-here":
            return templates.TemplateResponse(
                "index.html",
                {
                    "request": request,
                    "error": "OpenAI API key not configured. Please set up your API key."
                }
            )
        
        seo_content = generate_seo_content(
            video_title,
            transcript_content,
            all_keywords,
            OPENAI_API_KEY
        )
        
        # Create download package
        download_filename = create_seo_package(
            video_title,
            seo_content,
            all_keywords,
            TEMP_DIR
        )
        
        return templates.TemplateResponse(
            "results.html",
            {
                "request": request,
                "original_title": video_title,
                "titles": seo_content.get("titles", []),
                "description": seo_content.get("description", ""),
                "keywords": seo_content.get("keywords", []),
                "hashtags": seo_content.get("hashtags", []),
                "download_filename": download_filename
            }
        )
    
    except Exception as e:
        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "error": f"An error occurred: {str(e)}"
            }
        )


@app.get("/download/{filename}")
async def download_file(filename: str):
    """Download the SEO package file."""
    file_path = TEMP_DIR / filename
    if file_path.exists():
        return FileResponse(
            path=file_path,
            filename=filename,
            media_type="text/plain"
        )
    return {"error": "File not found"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
