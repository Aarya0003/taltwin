# 🎭 PasteMe

> PasteMe (formerly Digital Twin v1, earlier TalTwin / AI Voice Avatar).

PasteMe is an advanced AI-powered voice avatar system with lip-sync, debate mode, and hybrid TTS capabilities.

## ✨ Features

### 🎤 Voice & Audio
- **Hybrid TTS System**: Piper (local, free) + ElevenLabs (premium)
- **Gender-based Voice Selection**: Male and female voices
- **Speech-to-Text**: Faster Whisper for voice input
- **Voice Chat**: Real-time conversation with AI

### 🎬 Video & Lip-Sync
- **Wav2Lip Integration**: Realistic lip-sync generation
- **Face Enhancement**: GFPGAN for improved video quality
- **Real-time Video**: Synchronized audio-video playback

### 🤖 AI Modes
- **AI Assistant**: General-purpose AI helper
- **Parent Mode**: Warm, caring parental advice
- **Debate Mode**: Two AI debaters with different voices and personalities

### 🎯 Advanced Features
- **Gender Detection**: Automatic voice matching
- **Image Upload**: Custom avatar faces
- **Multi-round Debates**: Configurable debate rounds
- **Premium Toggle**: Switch between local and cloud TTS

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js (optional)
- FFmpeg
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Aarya0003/taltwin.git
   cd taltwin
   ```

2. **Install Python dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Download required models**
   ```bash
   # Run the model download script
   powershell -ExecutionPolicy Bypass -File ../download_piper_models.ps1
   ```

4. **Setup environment variables**
   ```bash
   # Create .env file in backend/ directory
   cp .env.example .env
   # Edit .env with your API keys
   ```

5. **Download Piper TTS**
   - Download from: https://github.com/rhasspy/piper/releases
   - Extract to `piper/` directory
   - Update `PIPER_BIN` path in `.env`

6. **Setup Wav2Lip**
   - Clone Wav2Lip repository
   - Download checkpoints
   - Update paths in `.env`

### Running the Application

1. **Start the backend**
   ```bash
   cd backend
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Open the frontend**
   ```bash
   # Open frontend/index.html in your browser
   # Or serve with a local server
   ```

## 🔧 Configuration

### Environment Variables (.env)

```env
# LLM API
GROQ_API_KEY=your_groq_api_key

# ElevenLabs TTS (Premium)
ELEVEN_API_KEY=your_elevenlabs_api_key
ELEVEN_VOICE_ID_MALE_1=voice_id_1
ELEVEN_VOICE_ID_MALE_2=voice_id_2
ELEVEN_VOICE_ID_FEMALE_1=voice_id_3
ELEVEN_VOICE_ID_FEMALE_2=voice_id_4

# Piper TTS (Local)
PIPER_BIN=path/to/piper.exe
USE_PREMIUM_TTS=false

# Wav2Lip
WAV2LIP_DIR=path/to/Wav2Lip
WAV2LIP_CHECKPOINT=path/to/checkpoint.pth
```

### Required Models

**Piper Voice Models** (Place in `backend/assets/models/piper/`):
- `en_US-lessac-medium.onnx` (Male voice)
- `en_US-amy-medium.onnx` (Female voice)
- Corresponding `.json` config files

**GFPGAN Models** (Place in `backend/gfpgan/weights/`):
- `detection_Resnet50_Final.pth`
- `parsing_parsenet.pth`

**Wav2Lip Models**:
- Download from Wav2Lip repository
- Place checkpoint in specified directory

## 🎮 Usage

### AI Assistant Mode
1. Select "🤖 AI Assistant"
2. Upload a face image (optional)
3. Choose voice gender (👨 Man / 👩 Woman)
4. Toggle voice quality (🎤 Standard / ✨ Premium)
5. Chat via text or voice input

### Parent Mode
1. Select "👨‍👩‍👧 Parent"
2. Same setup as AI Assistant
3. Get warm, caring parental advice

### Debate Mode
1. Select "⚔️ Debate"
2. Upload images for both debaters
3. Set gender for each debater
4. Choose voice quality
5. Enter debate topic
6. Watch AI debaters argue!

## 🏗️ Architecture

```
taltwin/
├── backend/                 # FastAPI backend
│   ├── routes/             # API endpoints
│   ├── services/           # Core services (TTS, STT, LLM)
│   ├── utils/              # Utilities
│   └── assets/             # Generated files
├── frontend/               # HTML/JS frontend
├── piper/                  # Piper TTS binary
└── docs/                   # Documentation
```

### Key Components

- **FastAPI Backend**: RESTful API with async support
- **Hybrid TTS**: Piper (local) + ElevenLabs (cloud)
- **Wav2Lip**: Real-time lip-sync generation
- **React Frontend**: Single-page application
- **WebRTC**: Voice input/output

## 🔊 Voice System

### Default Flow (Piper)
1. User selects gender
2. System uses local Piper model
3. Fast, free, offline generation

### Premium Flow (ElevenLabs)
1. User enables premium toggle
2. System selects voice ID based on gender
3. High-quality cloud generation
4. Falls back to Piper if API fails

## 🎯 API Endpoints

- `POST /chat` - Text chat with AI
- `POST /voice-chat` - Voice input chat
- `POST /debate-step` - Single debate turn
- `POST /detect-gender` - Face gender detection
- `POST /generate-video` - Lip-sync video generation

## 🛠️ Development

### Adding New Voices
1. Download Piper models or configure ElevenLabs voices
2. Update voice mappings in `services/tts_*.py`
3. Add voice IDs to `.env`

### Extending AI Modes
1. Add new mode to `MODE_PROMPTS` in frontend
2. Create corresponding system prompts
3. Update UI components

## 📚 Documentation

- `HYBRID_TTS_COMPLETE.md` - TTS system documentation
- `DEBATE_VOICE_TESTING_GUIDE.md` - Testing guide
- `PIPER_SETUP.md` - Piper installation guide

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [Piper TTS](https://github.com/rhasspy/piper) - Local text-to-speech
- [ElevenLabs](https://elevenlabs.io/) - Premium voice synthesis
- [Wav2Lip](https://github.com/Rudrabha/Wav2Lip) - Lip-sync generation
- [GFPGAN](https://github.com/TencentARC/GFPGAN) - Face enhancement
- [Groq](https://groq.com/) - Fast LLM inference

## 🐛 Troubleshooting

### Common Issues

**Voice not changing:**
- Check gender selection in UI
- Verify voice models are installed
- Check backend logs for voice selection

**ElevenLabs not working:**
- Verify API key in `.env`
- Check credit balance
- System will fallback to Piper

**Lip-sync not generating:**
- Check Wav2Lip installation
- Verify checkpoint paths
- Check FFmpeg installation

**Audio not playing:**
- Check browser audio permissions
- Verify file paths in backend logs
- Try different browser

### Getting Help

1. Check the documentation files
2. Review backend logs for errors
3. Open an issue on GitHub
4. Include error logs and configuration

---

**Built with ❤️ for realistic AI conversations**