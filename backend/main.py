from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from dotenv import load_dotenv
from pathlib import Path
import os

load_dotenv(override=True)

BASE_DIR = Path(__file__).parent
ASSETS_DIR = BASE_DIR / "assets"
ASSETS_DIR.mkdir(exist_ok=True)
(ASSETS_DIR / "audio").mkdir(exist_ok=True)
(ASSETS_DIR / "video").mkdir(exist_ok=True)
(ASSETS_DIR / "images").mkdir(exist_ok=True)

from routes.chat import router as chat_router
from routes.voice import router as voice_router
from routes.video import router as video_router
from routes.debate import router as debate_router
from routes.detect_gender import router as gender_router

app = FastAPI(
    title="AI Voice Avatar API",
    description="Real-time AI voice avatar backend with text chat, voice chat, and lip-sync video generation.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static assets
app.mount("/assets", StaticFiles(directory=str(ASSETS_DIR)), name="assets")

app.include_router(chat_router)
app.include_router(voice_router)
app.include_router(video_router)
app.include_router(debate_router)
app.include_router(gender_router)


@app.get("/", tags=["Health"])
async def root():
    return {"status": "ok", "message": "AI Voice Avatar API is running."}


@app.get("/app", tags=["Frontend"])
async def frontend():
    """Serve the frontend UI."""
    frontend_path = BASE_DIR.parent / "frontend" / "index.html"
    return FileResponse(str(frontend_path))
