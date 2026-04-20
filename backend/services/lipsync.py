"""
Lip-sync service using Wav2Lip.
Runs inference in a background thread (non-blocking).
"""
import os
import subprocess
import logging
import threading
from pathlib import Path
from typing import Callable, Optional

logger = logging.getLogger(__name__)

WAV2LIP_DIR        = os.getenv("WAV2LIP_DIR", str(Path(__file__).parent.parent.parent / "Wav2Lip"))
WAV2LIP_CHECKPOINT = os.getenv("WAV2LIP_CHECKPOINT", str(Path(WAV2LIP_DIR) / "checkpoints" / "Wav2Lip-SD-GAN.pt"))
WAV2LIP_SCRIPT     = str(Path(WAV2LIP_DIR) / "inference.py")


def _run_wav2lip(
    face_path: str,
    audio_path: str,
    output_path: str,
    on_complete: Optional[Callable[[str, Optional[Exception]], None]] = None,
) -> None:
    raw_output = output_path.replace(".mp4", "_raw.mp4")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    if not os.path.exists(WAV2LIP_SCRIPT):
        _fail(on_complete, output_path, f"Wav2Lip script not found: {WAV2LIP_SCRIPT}")
        return

    if not os.path.exists(WAV2LIP_CHECKPOINT):
        _fail(on_complete, output_path, f"Wav2Lip checkpoint not found: {WAV2LIP_CHECKPOINT}")
        return

    # No --box: let Wav2Lip auto-detect the face
    # --pads adds padding around detected face for better coverage
    # --face_det_batch_size 1 is safe for single images
    wav2lip_cmd = [
        "python", WAV2LIP_SCRIPT,
        "--checkpoint_path", WAV2LIP_CHECKPOINT,
        "--face",            face_path,
        "--audio",           audio_path,
        "--outfile",         raw_output,
        "--pads",            "0", "15", "0", "0",   # top, bottom, left, right padding
        "--face_det_batch_size", "1",
        "--wav2lip_batch_size",  "128",
        "--resize_factor",   "1",                   # no resize — use full resolution
        "--fps",             "25",
        "--nosmooth",
    ]

    logger.info(f"Running Wav2Lip: {' '.join(wav2lip_cmd)}")

    try:
        result = subprocess.run(
            wav2lip_cmd,
            capture_output=False,   # let output stream to server logs
            timeout=300,
            cwd=WAV2LIP_DIR,
        )
    except subprocess.TimeoutExpired:
        _fail(on_complete, output_path, "Wav2Lip timed out after 300s.")
        return
    except Exception as e:
        _fail(on_complete, output_path, str(e))
        return

    if result.returncode != 0:
        _fail(on_complete, output_path, f"Wav2Lip exited with code {result.returncode}")
        return

    # Re-encode for browser compatibility
    try:
        _ffmpeg_encode(raw_output, output_path)
    except RuntimeError as e:
        _fail(on_complete, output_path, str(e))
        return
    finally:
        if os.path.exists(raw_output):
            os.remove(raw_output)

    logger.info(f"Lip-sync complete: {output_path}")
    if on_complete:
        on_complete(output_path, None)


def _fail(on_complete, output_path, msg):
    logger.error(f"Lip-sync failed: {msg}")
    if on_complete:
        on_complete(output_path, RuntimeError(msg))


def _ffmpeg_encode(input_path: str, output_path: str) -> None:
    """Re-encode with h264_nvenc (GPU) falling back to libx264 (CPU), with sharpening filter."""
    # unsharp filter sharpens the mouth region without needing GFPGAN
    vf = "unsharp=5:5:1.5:5:5:0.0"
    for encoder in ("h264_nvenc", "libx264"):
        cmd = [
            "ffmpeg", "-y",
            "-i", input_path,
            "-vf", vf,
            "-c:v", encoder,
            "-preset", "fast" if encoder == "libx264" else "p4",
            "-crf" if encoder == "libx264" else "-cq", "18" if encoder == "libx264" else "24",
            "-c:a", "aac",
            "-movflags", "+faststart",
            output_path,
        ]
        logger.info(f"ffmpeg [{encoder}]: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, timeout=120)
        if result.returncode == 0:
            logger.info(f"ffmpeg encode done with {encoder}")
            return
        logger.warning(f"ffmpeg {encoder} failed: {result.stderr.decode('utf-8', errors='replace')[-200:]}")
    raise RuntimeError("ffmpeg encoding failed with both h264_nvenc and libx264.")


def generate_lipsync_async(
    face_path: str,
    audio_path: str,
    output_path: str,
    on_complete: Optional[Callable[[str, Optional[Exception]], None]] = None,
) -> threading.Thread:
    """Start lip-sync in a background thread. Returns immediately."""
    thread = threading.Thread(
        target=_run_wav2lip,
        args=(face_path, audio_path, output_path, on_complete),
        daemon=True,
    )
    thread.start()
    logger.info(f"Lip-sync thread {thread.ident} started.")
    return thread
