"""
Voice chat endpoint.
POST /voice-chat — upload audio, get transcription + LLM reply + TTS audio.
"""
import logging
from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from pydantic import BaseModel

from services.stt import transcribe
from services.llm import generate_reply
from services.tts_hybrid import generate_speech_hybrid
from utils.file_manager import save_audio_file, assets_relative_url

logger = logging.getLogger(__name__)
router = APIRouter(tags=["Voice Chat"])


class VoiceChatResponse(BaseModel):
    transcription: str
    reply: str
    audio_url: str


@router.post("/voice-chat", response_model=VoiceChatResponse)
async def voice_chat(
    audio: UploadFile = File(..., description="Audio file (wav or webm)."),
    use_premium_tts: bool = Form(default=False, description="Use ElevenLabs (premium) TTS"),
    gender: str = Form(default="Man", description="Voice gender: 'Man' or 'Woman'"),
):
    """
    Full voice chat pipeline:
    1. Transcribe uploaded audio with faster-whisper.
    2. Send transcription to Groq LLM.
    3. Convert reply to speech with hybrid TTS (Piper or ElevenLabs).
    4. Return transcription, reply text, and audio URL.
    """
    # 1. Save uploaded audio
    try:
        audio_path = await save_audio_file(audio, prefix="input")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    # 2. Transcribe
    try:
        transcription = transcribe(audio_path)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=f"STT error: {e}")

    if not transcription:
        raise HTTPException(status_code=422, detail="Could not transcribe audio — empty result.")

    # 3. LLM reply
    try:
        reply = generate_reply(transcription)
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=f"LLM error: {e}")

    # 4. Hybrid TTS
    try:
        import random, os
        
        # Select voice based on premium mode and gender
        if use_premium_tts:
            # ElevenLabs - pick voice based on gender
            if gender == "Woman":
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
        else:
            voice_id = None
        
        audio_file_path = generate_speech_hybrid(
            reply,
            gender=gender,
            use_premium=use_premium_tts,
            voice_id=voice_id
        )
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=f"TTS error: {e}")

    audio_url = assets_relative_url(audio_file_path)
    logger.info(f"Voice chat complete. Audio: {audio_url}")

    return VoiceChatResponse(
        transcription=transcription,
        reply=reply,
        audio_url=audio_url,
    )
