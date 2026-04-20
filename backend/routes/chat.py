"""
Text chat endpoint.
POST /chat — send a message, get an LLM reply + TTS audio.
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from services.llm import generate_reply
from services.tts_hybrid import generate_speech_hybrid
from utils.file_manager import assets_relative_url

router = APIRouter(tags=["Text Chat"])


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, description="User message text.")
    system_prompt: str = Field(default=None, description="Optional system prompt for role-play.")
    use_premium_tts: bool = Field(default=False, description="Use ElevenLabs (premium) instead of Piper (local).")
    gender: str = Field(default="Man", description="Voice gender: 'Man' or 'Woman'.")


class ChatResponse(BaseModel):
    reply: str
    audio_url: Optional[str] = None


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Send a text message, receive an AI reply + TTS audio URL.
    """
    import logging
    logger = logging.getLogger(__name__)
    
    logger.info(f"=== Chat endpoint called ===")
    logger.info(f"Gender: {request.gender}, Use Premium: {request.use_premium_tts}")
    
    try:
        reply = generate_reply(request.message, system_prompt=request.system_prompt)
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=str(e))

    # Generate TTS audio using hybrid system
    audio_url = None
    try:
        import random, os
        
        # Select voice based on premium mode and gender
        if request.use_premium_tts:
            # ElevenLabs - pick voice based on gender
            logger.info(f"Selecting ElevenLabs voice for gender: {request.gender}")
            if request.gender == "Woman":
                voice_candidates = [v for v in [
                    os.getenv("ELEVEN_VOICE_ID_FEMALE_1"),
                    os.getenv("ELEVEN_VOICE_ID_FEMALE_2"),
                ] if v]
            else:
                voice_candidates = [v for v in [
                    os.getenv("ELEVEN_VOICE_ID_MALE_1"),
                    os.getenv("ELEVEN_VOICE_ID_MALE_2"),
                ] if v]
            voice_id = random.choice(voice_candidates) if voice_candidates else None
            logger.info(f"Selected voice_id: {voice_id} from candidates: {voice_candidates}")
        else:
            voice_id = None
            logger.info(f"Using Piper (local TTS) with gender: {request.gender}")
        
        audio_path = generate_speech_hybrid(
            reply, 
            gender=request.gender,
            use_premium=request.use_premium_tts,
            voice_id=voice_id
        )
        audio_url = assets_relative_url(audio_path)
    except RuntimeError as e:
        logger.error(f"TTS failed: {e}")

    return ChatResponse(reply=reply, audio_url=audio_url)
