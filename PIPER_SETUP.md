# Piper Voice Models Setup

## ✅ Piper Binary: Already Installed
Location: `C:\Users\Lenovo\Desktop\taltwin\piper\piper.exe`

## 📥 Download Voice Models

You need to download voice model files to enable local TTS.

### Recommended Models:

#### **Male Voice (English US)**
- Model: `en_US-lessac-medium`
- Download: https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx
- Config: https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx.json

#### **Female Voice (English US)**
- Model: `en_US-amy-medium`
- Download: https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/amy/medium/en_US-amy-medium.onnx
- Config: https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/amy/medium/en_US-amy-medium.onnx.json

### Installation Steps:

1. **Download the 4 files above** (2 `.onnx` files + 2 `.onnx.json` files)

2. **Place them in:** `backend/assets/models/piper/`

3. **Verify files:**
   ```
   backend/assets/models/piper/
   ├── en_US-lessac-medium.onnx
   ├── en_US-lessac-medium.onnx.json
   ├── en_US-amy-medium.onnx
   └── en_US-amy-medium.onnx.json
   ```

4. **Restart the backend server** (it will auto-reload)

5. **Test in the frontend:**
   - Open debate mode
   - Toggle OFF = Piper (local, free)
   - Toggle ON = ElevenLabs (premium)

## 🔍 Browse All Available Voices

Visit: https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US

You can choose different voices based on quality and speed:
- `low` = Fastest, lower quality
- `medium` = Balanced (recommended)
- `high` = Slower, higher quality

## 🧪 Test Piper Manually

After downloading models, test with:

```powershell
cd backend/assets/models/piper
echo "Hello, this is a test." | & "C:\Users\Lenovo\Desktop\taltwin\piper\piper.exe" --model en_US-lessac-medium.onnx --output_file test.wav
```

This will create `test.wav` - play it to verify the voice works!

## ⚙️ Current Configuration

Your `.env` file is already configured:
```
USE_PREMIUM_TTS=false
PIPER_BIN=C:\Users\Lenovo\Desktop\taltwin\piper\piper.exe
```

## 🎯 How the System Works

**Default (Toggle OFF):**
- Uses Piper TTS (local, free, offline)
- No API credits consumed
- Requires voice models downloaded

**Premium (Toggle ON):**
- Uses ElevenLabs TTS (cloud, premium)
- Consumes API credits
- Higher quality voices

**Fallback Logic:**
- If Piper fails → tries ElevenLabs
- If ElevenLabs fails → tries Piper
- System always tries to generate audio
