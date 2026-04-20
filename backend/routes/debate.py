"""
Debate step endpoint.
POST /debate-step — generate ONE speaker turn at a time with video generation.
"""
import os
import random
import logging
from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from pydantic import BaseModel
from typing import Optional

from services.llm import generate_reply
from services.tts_hybrid import generate_speech_hybrid
from services.lipsync import generate_lipsync_async
from utils.file_manager import assets_relative_url, generate_video_output_path
import threading

logger = logging.getLogger(__name__)
router = APIRouter(tags=["Debate"])

# In-memory debate history keyed by session_id
_debate_history: dict[str, list[str]] = {}

# Track video generation status
_video_status: dict[str, dict] = {}


class DebateStepResponse(BaseModel):
    text: str
    audio_url: str
    video_url: str
    session_id: str


@router.post("/debate-step", response_model=DebateStepResponse)
async def debate_step(
    topic: str = Form(...),
    speaker: str = Form(...),          # "A" or "B"
    round_num: int = Form(...),
    session_id: str = Form(...),       # unique per debate session
    previous_text: str = Form(""),     # last speaker's text for context
    gender: str = Form("Man"),         # detected gender for voice selection
    image: UploadFile = File(...),     # speaker's face image
    use_premium_tts: bool = Form(default=False, description="Use ElevenLabs (premium) TTS"),
):
    """
    Generate ONE debate turn for the given speaker.
    Returns text + audio URL + video URL.
    Video is generated synchronously before returning.
    """
    if speaker not in ("A", "B"):
        raise HTTPException(status_code=400, detail="speaker must be 'A' or 'B'")

    logger.info(f"=" * 70)
    logger.info(f"=== DEBATE STEP START ===")
    logger.info(f"Speaker: {speaker}")
    logger.info(f"Round: {round_num}")
    logger.info(f"Gender: {gender}")
    logger.info(f"Premium TTS: {use_premium_tts}")
    logger.info(f"=" * 70)

    # Build system prompt
    if speaker == "A":
        system = (
            f"You are Debater A in a debate. Argue strongly IN FAVOR of: \"{topic}\". "
            f"Be passionate and concise — 2 to 3 sentences only. "
            f"If there is a previous argument, respond to it directly."
        )
    else:
        system = (
            f"You are Debater B in a debate. Argue strongly AGAINST: \"{topic}\". "
            f"Be passionate and concise — 2 to 3 sentences only. "
            f"If there is a previous argument, respond to it directly."
        )

    # Build user message
    if previous_text:
        message = f'The previous argument was: "{previous_text}". Now give your response.'
    else:
        message = f'Start the debate. The topic is: "{topic}". Give your opening argument.'

    # Generate reply
    try:
        text = generate_reply(message, system_prompt=system)
        logger.info(f"Generated text for {speaker}: {text[:100]}...")
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=str(e))

    # Generate TTS using hybrid system - ALWAYS use ElevenLabs for debate mode
    # Select voice based on gender
    logger.info(f"[DEBATE TTS] Speaker {speaker} - Selecting voice for gender: {gender}")
    
    if gender == "Woman":
        candidates = [
            os.getenv("ELEVEN_VOICE_ID_FEMALE_1"),
            os.getenv("ELEVEN_VOICE_ID_FEMALE_2"),
        ]
    else:  # Man
        candidates = [
            os.getenv("ELEVEN_VOICE_ID_MALE_1"),
            os.getenv("ELEVEN_VOICE_ID_MALE_2"),
        ]
    
    voice_id = random.choice([v for v in candidates if v])
    logger.info(f"[DEBATE TTS] Speaker {speaker} - Selected voice ID: {voice_id} for gender: {gender}")

    try:
        logger.info(f"[DEBATE TTS] Speaker {speaker} - Calling generate_speech_hybrid(gender={gender}, use_premium={use_premium_tts}, voice_id={voice_id})")
        audio_path = generate_speech_hybrid(
            text,
            gender=gender,
            use_premium=use_premium_tts,
            voice_id=voice_id
        )
        audio_url = assets_relative_url(audio_path)
        logger.info(f"[DEBATE TTS] Speaker {speaker} - Generated audio: {audio_url}")
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=f"TTS error: {e}")

    # Save uploaded image
    from utils.file_manager import save_image_file
    try:
        image_path = await save_image_file(image, prefix=f"debate_{speaker}_{session_id}")
        logger.info(f"Saved image for {speaker}: {image_path}")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Image save error: {e}")

    # Generate video synchronously
    video_url = None
    try:
        logger.info(f"Generating video for: Speaker {speaker}, Round {round_num}")
        
        # Generate unique video path
        video_path = generate_video_output_path(prefix=f"debate_{speaker}_r{round_num}_{session_id[:8]}")
        
        # Run lipsync synchronously by using a threading event
        video_ready = threading.Event()
        video_error = [None]
        
        def on_complete(path, error):
            if error:
                video_error[0] = error
                logger.error(f"Video generation failed for {speaker}: {error}")
            else:
                logger.info(f"Video saved at: {path}")
            video_ready.set()
        
        # Start video generation
        generate_lipsync_async(
            face_path=image_path,
            audio_path=audio_path,
            output_path=video_path,
            on_complete=on_complete
        )
        
        # Wait for completion (max 120 seconds)
        if video_ready.wait(timeout=120):
            if video_error[0] is None:
                video_url = assets_relative_url(video_path)
                logger.info(f"Video URL: {video_url}")
            else:
                logger.warning(f"Video generation failed, will use image fallback")
        else:
            logger.warning(f"Video generation timed out for {speaker}")
            
    except Exception as e:
        logger.error(f"Video generation error for {speaker}: {e}")
        # Continue without video - frontend will show image

    # Return video_url even if None - frontend will handle fallback
    return DebateStepResponse(
        text=text,
        audio_url=audio_url,
        video_url=video_url or "",  # Empty string if no video
        session_id=session_id,
    )
