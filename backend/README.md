# AI Voice Avatar — FastAPI Backend

## Quick Start

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

API docs: http://localhost:8000/docs

---

## Environment Variables (`.env`)

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | Your Groq API key |
| `PIPER_BIN` | Path to `piper` binary (default: `piper` in PATH) |
| `PIPER_MODEL` | Path to Piper `.onnx` model file |
| `WAV2LIP_DIR` | Path to cloned Wav2Lip repo (default: `./Wav2Lip`) |
| `WAV2LIP_CHECKPOINT` | Path to Wav2Lip `.pth` checkpoint |
| `WAV2LIP_BOX` | Fixed face bounding box `y1,y2,x1,x2` (default: `50,300,80,280`) |

---

## Endpoints

| Method | Path | Description |
|---|---|---|
| POST | `/chat` | Text chat with Groq LLM |
| POST | `/voice-chat` | Voice → STT → LLM → TTS pipeline |
| POST | `/generate-video` | Async lip-sync video generation |
| GET | `/video-status?video_url=...` | Poll video readiness |
| GET | `/assets/...` | Serve generated audio/video files |

---

## External Dependencies

### 1. Groq API
Sign up at https://console.groq.com and set `GROQ_API_KEY`.

### 2. Piper TTS
Download binary + voice model from https://github.com/rhasspy/piper/releases  
Place `.onnx` and `.onnx.json` in `assets/models/piper/`  
Set `PIPER_BIN` and `PIPER_MODEL` env vars if not using defaults.

### 3. Wav2Lip
```bash
git clone https://github.com/Rudrabha/Wav2Lip
cd Wav2Lip
pip install -r requirements.txt
# Download checkpoint wav2lip_gan.pth into Wav2Lip/checkpoints/
```
Set `WAV2LIP_DIR` to the cloned repo path.

### 4. ffmpeg
Install ffmpeg with NVENC support for GPU encoding, or standard ffmpeg for CPU (libx264 fallback).

### 5. GPU (optional but recommended)
Install PyTorch with CUDA for faster-whisper GPU acceleration:
```bash
pip install torch --index-url https://download.pytorch.org/whl/cu121
```

---

## Project Structure

```
backend/
├── main.py                  # FastAPI app entry point
├── routes/
│   ├── chat.py              # POST /chat
│   ├── voice.py             # POST /voice-chat
│   └── video.py             # POST /generate-video
├── services/
│   ├── llm.py               # Groq API client
│   ├── stt.py               # faster-whisper STT
│   ├── tts.py               # Piper TTS
│   └── lipsync.py           # Wav2Lip async runner
├── utils/
│   └── file_manager.py      # Upload handling & path utils
├── assets/
│   ├── audio/               # Input & output audio files
│   ├── video/               # Generated lip-sync videos
│   ├── images/              # Uploaded face images
│   └── models/piper/        # Piper voice model files
├── requirements.txt
└── .env
```
