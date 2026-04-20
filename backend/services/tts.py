"""
Text-to-Speech service using ElevenLabs API.
Saves MP3 audio to assets/audio/ and returns the file path.
"""
import os
import uuid
import logging
import requests
from pathlib import Path

logger = logging.getLogger(__name__)

ELEVENLABS_API_URL = "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
ASSETS_AUDIO_DIR = Path(__file__).parent.parent / "assets" / "audio"


def generate_speech(text: str, voice_id: str = None) -> str:
    """
    Convert text to speech via ElevenLabs and save as an MP3 file.

    Args:
        text: Text to synthesize.
        voice_id: ElevenLabs voice ID. Falls back to ELEVEN_VOICE_ID env var.

    Returns:
        Absolute path to the saved MP3 file.

    Raises:
        RuntimeError: On missing config, API error, or empty response.
    """
    api_key = os.getenv("ELEVEN_API_KEY")
    
    # Log the voice_id parameter received
    logger.info(f"=== ElevenLabs TTS called ===")
    logger.info(f"Voice ID parameter: {voice_id}")
    
    # Only use env fallback if voice_id is None
    if voice_id is None:
        voice_id = os.getenv("ELEVEN_VOICE_ID")
        logger.info(f"No voice_id provided, using env fallback: {voice_id}")
    else:
        logger.info(f"Using provided voice_id: {voice_id}")

    if not api_key:
        raise RuntimeError("ELEVEN_API_KEY is not set in environment variables.")
    if not voice_id:
        raise RuntimeError("No voice ID provided and ELEVEN_VOICE_ID is not set.")

    ASSETS_AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    output_path = ASSETS_AUDIO_DIR / f"response_{uuid.uuid4().hex}.mp3"

    url = ELEVENLABS_API_URL.format(voice_id=voice_id)
    headers = {
        "xi-api-key": api_key,
        "Content-Type": "application/json",
    }
    payload = {
        "text": text,
        "model_id": "eleven_multilingual_v2",
    }

    logger.info(f"Calling ElevenLabs TTS for {len(text)} chars with voice_id: {voice_id}")

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        response.raise_for_status()
    except requests.exceptions.Timeout:
        raise RuntimeError("ElevenLabs API request timed out.")
    except requests.exceptions.HTTPError:
        try:
            detail = response.json().get("detail", {}).get("message", response.text)
        except Exception:
            detail = response.text
        raise RuntimeError(f"ElevenLabs API error {response.status_code}: {detail}")
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"ElevenLabs API request failed: {e}")

    audio_bytes = response.content
    if not audio_bytes:
        raise RuntimeError("ElevenLabs returned an empty audio response.")

    output_path.write_bytes(audio_bytes)
    logger.info(f"ElevenLabs audio saved to: {output_path}")
    return str(output_path)
