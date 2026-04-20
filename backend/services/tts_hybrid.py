"""
Hybrid TTS service that switches between Piper (local) and ElevenLabs (premium).
Default: Piper (free, offline)
Premium: ElevenLabs (high quality, requires credits)
"""
import os
import logging
from typing import Optional

from .tts_piper import generate_speech_piper
from .tts import generate_speech as generate_speech_elevenlabs

logger = logging.getLogger(__name__)

# Global config - can be overridden per request
USE_PREMIUM_TTS = os.getenv("USE_PREMIUM_TTS", "false").lower() == "true"


def generate_speech_hybrid(
    text: str,
    gender: str = "Man",
    use_premium: Optional[bool] = None,
    voice_id: Optional[str] = None,
) -> str:
    """
    Generate speech using hybrid TTS system.
    
    Args:
        text: Text to synthesize.
        gender: "Man" or "Woman" for voice selection.
        use_premium: If True, use ElevenLabs. If False, use Piper. If None, use global config.
        voice_id: Specific ElevenLabs voice ID (only used if use_premium=True).
    
    Returns:
        Absolute path to the saved audio file.
    
    Raises:
        RuntimeError: On TTS failure.
    """
    # Determine which TTS to use
    # If voice_id is provided, always use ElevenLabs (premium)
    if voice_id is not None:
        should_use_premium = True
        logger.info(f"Voice ID provided ({voice_id}), forcing ElevenLabs TTS")
    else:
        should_use_premium = use_premium if use_premium is not None else USE_PREMIUM_TTS
    
    logger.info(f"=== Hybrid TTS called ===")
    logger.info(f"Gender: {gender}, Use Premium: {should_use_premium}, Voice ID: {voice_id}")
    
    if should_use_premium:
        logger.info(f"Using ElevenLabs TTS (premium) for {len(text)} chars")
        try:
            return generate_speech_elevenlabs(text, voice_id=voice_id)
        except Exception as e:
            logger.error(f"ElevenLabs TTS failed: {e}. Falling back to Piper.")
            # Fallback to Piper if ElevenLabs fails
            return generate_speech_piper(text, gender=gender)
    else:
        logger.info(f"Using Piper TTS (local) for {len(text)} chars, gender: {gender}")
        try:
            return generate_speech_piper(text, gender=gender)
        except Exception as e:
            logger.error(f"Piper TTS failed: {e}")
            # If Piper fails and ElevenLabs is available, try it as fallback
            if os.getenv("ELEVEN_API_KEY"):
                logger.info("Falling back to ElevenLabs TTS")
                return generate_speech_elevenlabs(text, voice_id=voice_id)
            else:
                raise RuntimeError(f"Piper TTS failed and no ElevenLabs API key available: {e}")
