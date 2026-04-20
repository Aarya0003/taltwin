"""
Lip-sync video generation endpoint.
POST /generate-video — upload image + audio, run Wav2Lip asynchronously.
Gender is detected from the image for logging purposes.
"""
import logging
from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel

from services.lipsync import generate_lipsync_async
from services.gender_detect import detect_gender
from utils.file_manager import (
    save_audio_file,
    save_image_file,
    generate_video_output_path,
    assets_relative_url,
)

logger = logging.getLogger(__name__)
router = APIRouter(tags=["Lip-Sync Video"])


class VideoResponse(BaseModel):
    video_url: str
    gender: str
    message: str


def _on_lipsync_complete(output_path: str, error) -> None:
    if error:
        logger.error(f"Lip-sync failed for '{output_path}': {error}")
    else:
        logger.info(f"Lip-sync done: '{output_path}'")


@router.post("/generate-video", response_model=VideoResponse)
async def generate_video(
    image: UploadFile = File(..., description="Face image (jpg, png, etc.)"),
    audio: UploadFile = File(..., description="Audio file (mp3, wav, etc.)"),
):
    """
    Generate a lip-synced video from a face image and audio file.
    - Detects gender from the face image.
    - Runs Wav2Lip in a background thread (non-blocking).
    - Returns video_url immediately — poll /video-status until ready.
    """
    # Save uploads
    try:
        image_path = await save_image_file(image, prefix="face")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=f"Image error: {e}")

    try:
        audio_path = await save_audio_file(audio, prefix="lipsync_audio")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=f"Audio error: {e}")

    # Detect gender (best-effort)
    try:
        gender = detect_gender(image_path)
    except Exception as e:
        logger.warning(f"Gender detection failed: {e} — defaulting to Man.")
        gender = "Man"

    logger.info(f"Gender detected: {gender}")

    # Queue Wav2Lip
    output_path = generate_video_output_path(prefix="output")
    video_url = assets_relative_url(output_path)

    generate_lipsync_async(
        face_path=image_path,
        audio_path=audio_path,
        output_path=output_path,
        on_complete=_on_lipsync_complete,
    )

    return VideoResponse(
        video_url=video_url,
        gender=gender,
        message="Lip-sync started. Poll video_url until ready.",
    )


@router.get("/video-status", tags=["Lip-Sync Video"])
async def video_status(video_url: str):
    """Check if a generated video is ready. Returns { ready: bool }."""
    from pathlib import Path
    assets_dir = Path(__file__).parent.parent / "assets"
    rel = video_url.lstrip("/assets/").lstrip("assets/")
    file_path = assets_dir / rel
    ready = file_path.exists() and file_path.stat().st_size > 0
    return {"video_url": video_url, "ready": ready}
