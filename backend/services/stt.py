"""
Speech-to-Text service using faster-whisper.
Model is loaded once globally to avoid reloading on every request.
"""
import os
import logging
from faster_whisper import WhisperModel

logger = logging.getLogger(__name__)

_MODEL_SIZE = "base"

# Global model instance — loaded once at import time
_whisper_model: WhisperModel = None


def _cuda_available() -> bool:
    try:
        import torch
        return torch.cuda.is_available()
    except ImportError:
        return False


# Determine compute device after helper is defined
_DEVICE = "cuda" if _cuda_available() else "cpu"
_COMPUTE_TYPE = "float16" if _DEVICE == "cuda" else "int8"


def _get_model() -> WhisperModel:
    global _whisper_model
    if _whisper_model is None:
        logger.info(f"Loading Whisper model '{_MODEL_SIZE}' on {_DEVICE} ({_COMPUTE_TYPE})...")
        _whisper_model = WhisperModel(_MODEL_SIZE, device=_DEVICE, compute_type=_COMPUTE_TYPE)
        logger.info("Whisper model loaded.")
    return _whisper_model


def transcribe(audio_path: str) -> str:
    """
    Transcribe an audio file to text.

    Args:
        audio_path: Path to the audio file (wav, mp3, webm, etc.)

    Returns:
        Transcribed text string.

    Raises:
        FileNotFoundError: If audio file does not exist.
        RuntimeError: On transcription failure.
    """
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    model = _get_model()

    try:
        segments, info = model.transcribe(audio_path, beam_size=5)
        text = " ".join(segment.text.strip() for segment in segments).strip()
        logger.info(f"Transcribed ({info.language}): {text[:80]}...")
        return text
    except Exception as e:
        raise RuntimeError(f"Transcription failed: {e}")
