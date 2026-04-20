"""
Text-to-Speech service using Piper (local TTS).
Fast, free, and works offline.
"""
import os
import uuid
import logging
import subprocess
from pathlib import Path

logger = logging.getLogger(__name__)

PIPER_BIN = os.getenv("PIPER_BIN", "piper")  # Path to piper binary
PIPER_MODEL_DIR = Path(__file__).parent.parent / "assets" / "models" / "piper"
ASSETS_AUDIO_DIR = Path(__file__).parent.parent / "assets" / "audio"

# Default models for different genders
PIPER_MODELS = {
    "Man": "en_US-lessac-medium.onnx",      # Male voice
    "Woman": "en_US-amy-medium.onnx",       # Female voice
}


def generate_speech_piper(text: str, gender: str = "Man") -> str:
    """
    Convert text to speech using Piper (local TTS).

    Args:
        text: Text to synthesize.
        gender: "Man" or "Woman" to select voice model.

    Returns:
        Absolute path to the saved WAV file.

    Raises:
        RuntimeError: On Piper execution error or missing model.
    """
    logger.info(f"=== Piper TTS called with gender: {gender} ===")
    
    ASSETS_AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    output_path = ASSETS_AUDIO_DIR / f"piper_{uuid.uuid4().hex}.wav"

    # Select model based on gender
    model_name = PIPER_MODELS.get(gender, PIPER_MODELS["Man"])
    model_path = PIPER_MODEL_DIR / model_name
    
    logger.info(f"Selected model for gender '{gender}': {model_name}")
    logger.info(f"Model path: {model_path}")
    
    # Check if model exists
    if not model_path.exists():
        logger.warning(f"Piper model not found: {model_path}. Using default model if available.")
        # Try to find any .onnx model in the directory
        available_models = list(PIPER_MODEL_DIR.glob("*.onnx"))
        if not available_models:
            raise RuntimeError(
                f"No Piper models found in {PIPER_MODEL_DIR}. "
                f"Please download models from https://github.com/rhasspy/piper/releases"
            )
        model_path = available_models[0]
        logger.info(f"Using available model: {model_path.name}")

    # Run Piper
    cmd = [
        PIPER_BIN,
        "--model", str(model_path),
        "--output_file", str(output_path),
    ]

    logger.info(f"=" * 70)
    logger.info(f"PIPER TTS EXECUTION")
    logger.info(f"Gender: {gender}")
    logger.info(f"Model: {model_name}")
    logger.info(f"Full path: {model_path}")
    logger.info(f"Command: {' '.join(cmd)}")
    logger.info(f"Output: {output_path}")
    logger.info(f"=" * 70)

    try:
        result = subprocess.run(
            cmd,
            input=text.encode('utf-8'),
            capture_output=True,
            timeout=30,
            check=True,
        )
        logger.info(f"✅ PIPER SUCCESS - Gender: {gender}, Model: {model_name}")
        logger.info(f"   Output file: {output_path.name}")
        logger.info(f"   File size: {output_path.stat().st_size} bytes")
    except subprocess.TimeoutExpired:
        raise RuntimeError("Piper TTS timed out after 30s.")
    except subprocess.CalledProcessError as e:
        error_msg = e.stderr.decode('utf-8', errors='replace') if e.stderr else str(e)
        raise RuntimeError(f"Piper TTS failed: {error_msg}")
    except FileNotFoundError:
        raise RuntimeError(
            f"Piper binary not found: {PIPER_BIN}. "
            f"Please install Piper from https://github.com/rhasspy/piper/releases"
        )
    except Exception as e:
        raise RuntimeError(f"Piper TTS error: {e}")

    if not output_path.exists() or output_path.stat().st_size == 0:
        raise RuntimeError("Piper TTS produced no output.")

    return str(output_path)
