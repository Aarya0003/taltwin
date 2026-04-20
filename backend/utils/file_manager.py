"""
File manager utility — safe upload handling with unique filenames.
"""
import os
import uuid
import logging
from pathlib import Path
from fastapi import UploadFile

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).parent.parent / "assets"

ALLOWED_AUDIO_EXTENSIONS = {".wav", ".webm", ".mp3", ".ogg", ".flac", ".m4a"}
ALLOWED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".webp"}


def _safe_extension(filename: str, allowed: set) -> str:
    ext = Path(filename).suffix.lower()
    if ext not in allowed:
        raise ValueError(f"File extension '{ext}' is not allowed. Allowed: {allowed}")
    return ext


def _unique_path(directory: Path, prefix: str, ext: str) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    unique_name = f"{prefix}_{uuid.uuid4().hex}{ext}"
    return directory / unique_name


async def save_audio_file(file: UploadFile, prefix: str = "audio") -> str:
    """
    Save an uploaded audio file to assets/audio/.

    Args:
        file: FastAPI UploadFile object.
        prefix: Filename prefix.

    Returns:
        Absolute path to the saved file.
    """
    ext = _safe_extension(file.filename or ".wav", ALLOWED_AUDIO_EXTENSIONS)
    dest = _unique_path(BASE_DIR / "audio", prefix, ext)

    content = await file.read()
    if not content:
        raise ValueError("Uploaded audio file is empty.")

    dest.write_bytes(content)
    logger.info(f"Saved audio file: {dest}")
    return str(dest)


async def save_image_file(file: UploadFile, prefix: str = "image") -> str:
    """
    Save an uploaded image file to assets/images/.

    Args:
        file: FastAPI UploadFile object.
        prefix: Filename prefix.

    Returns:
        Absolute path to the saved file.
    """
    ext = _safe_extension(file.filename or ".jpg", ALLOWED_IMAGE_EXTENSIONS)
    dest = _unique_path(BASE_DIR / "images", prefix, ext)

    content = await file.read()
    if not content:
        raise ValueError("Uploaded image file is empty.")

    dest.write_bytes(content)
    logger.info(f"Saved image file: {dest}")
    return str(dest)


def generate_audio_output_path(prefix: str = "response") -> str:
    """Return a unique path for a TTS output WAV file."""
    dest = _unique_path(BASE_DIR / "audio", prefix, ".wav")
    return str(dest)


def generate_video_output_path(prefix: str = "output") -> str:
    """Return a unique path for a lip-sync output MP4 file."""
    dest = _unique_path(BASE_DIR / "video", prefix, ".mp4")
    return str(dest)


def assets_relative_url(abs_path: str) -> str:
    """
    Convert an absolute assets path to a URL path served by /assets.

    Example: /project/backend/assets/audio/foo.wav → /assets/audio/foo.wav
    """
    try:
        rel = Path(abs_path).relative_to(BASE_DIR)
        return f"/assets/{rel.as_posix()}"
    except ValueError:
        return f"/assets/{Path(abs_path).name}"
