# 🚀 Quick Start Guide - Voice Controls

## ✅ System Status

- **Backend**: Running on http://localhost:8000
- **Frontend**: Open in your browser
- **Piper TTS**: Installed and working
- **ElevenLabs**: Available for premium mode

---

## 🎮 How to Use

### 🤖 AI Assistant Mode

1. **Select Mode**: Click "🤖 AI Assistant"
2. **Upload Image**: Click "📷 Upload Face Image" (optional)
3. **Choose Voice Quality**:
   - ☐ 🎤 Standard Voice (Piper) - FREE
   - ☑ ✨ Premium Voice (ElevenLabs) - CREDITS
4. **Select Gender**: 
   - 👨 Man
   - 👩 Woman
5. **Chat**: Type or use microphone
6. **Enjoy**: Avatar talks with selected voice!

---

### 👨‍👩‍👧 Parent Mode

1. **Select Mode**: Click "👨‍👩‍👧 Parent"
2. **Upload Image**: Upload parent's photo (optional)
3. **Choose Voice Quality**: Toggle Piper/ElevenLabs
4. **Select Gender**: Man or Woman
5. **Ask for Advice**: Get parental guidance
6. **Listen**: Hear warm, caring responses

---

### ⚔️ Debate Mode

1. **Select Mode**: Click "⚔️ Debate"
2. **Upload Images**: 
   - Debater A photo
   - Debater B photo
3. **Set Genders**:
   - Debater A: 👨 Man or 👩 Woman
   - Debater B: 👨 Man or 👩 Woman
4. **Choose Voice Quality**: Toggle for both debaters
5. **Enter Topic**: e.g., "AI will replace human jobs"
6. **Select Rounds**: 1-5 rounds
7. **Start Debate**: Watch them argue!

---

## 💡 Tips

### Save Money:
- **Use Piper (toggle OFF)** for everyday use
- **Use ElevenLabs (toggle ON)** for important presentations
- **Mix and match**: Piper for testing, ElevenLabs for final

### Voice Quality:
- **Piper**: Fast, good quality, works offline
- **ElevenLabs**: Premium quality, more natural, requires internet

### Gender Selection:
- **Man**: Deeper voice, masculine tone
- **Woman**: Higher voice, feminine tone
- **Works with both** Piper and ElevenLabs

### Debate Mode:
- **Different genders** make debates more interesting
- **Premium voices** sound more realistic
- **Standard voices** are faster to generate

---

## 🎯 Quick Test

### Test 1: Standard Voice (Free)
1. Go to AI Assistant
2. Toggle OFF (🎤 Standard Voice)
3. Select 👨 Man
4. Type: "Tell me a joke"
5. Listen to Piper voice

### Test 2: Premium Voice (Credits)
1. Toggle ON (✨ Premium Voice)
2. Select 👩 Woman
3. Type: "Tell me a story"
4. Listen to ElevenLabs voice
5. Compare quality!

### Test 3: Debate
1. Go to Debate mode
2. Upload two photos
3. Set Debater A: Man, Debater B: Woman
4. Toggle OFF (use Piper)
5. Topic: "Cats are better than dogs"
6. Start and enjoy!

---

## 🔧 Troubleshooting

### No Audio Playing:
- Check browser console for errors
- Verify backend is running (http://localhost:8000)
- Check volume settings

### Wrong Gender Voice:
- Verify gender dropdown selection
- Check console logs for voice selection
- Refresh page and try again

### Premium Voice Not Working:
- Check ELEVEN_API_KEY in .env
- Verify API credits available
- System will fallback to Piper automatically

### Piper Voice Not Working:
- Check voice models in backend/assets/models/piper/
- Verify PIPER_BIN path in .env
- System will fallback to ElevenLabs if available

---

## 📊 What You'll See

### Browser Console (Standard Voice):
```
Using Piper TTS (local) for 25 chars
Piper TTS completed: C:\...\piper_abc123.wav
```

### Browser Console (Premium Voice):
```
Using ElevenLabs TTS (premium) for 25 chars
Selected ElevenLabs voice ID: pNInz6obpgDQGcFmaJgB
```

### Backend Logs:
```
INFO: Using Piper TTS (local) for 25 chars
INFO: Generated audio: /assets/audio/piper_abc123.wav
```

---

## 🎉 Enjoy!

You now have full control over:
- ✅ Voice quality (Standard vs Premium)
- ✅ Voice gender (Man vs Woman)
- ✅ Cost management (Free vs Credits)
- ✅ All modes (Assistant, Parent, Debate)

**Have fun experimenting with different combinations!** 🎊
