# ✅ Voice Selection - FINAL STATUS

## 🎯 What Was Fixed

The system now **correctly selects voices based on gender** for debate mode:

1. ✅ **Gender parameter is passed** from frontend to backend
2. ✅ **Voice ID is selected** based on gender (Male 1/2 or Female 1/2)
3. ✅ **ElevenLabs is used** when voice_id is provided (regardless of toggle)
4. ✅ **Fallback to Piper** works correctly with gender-based models

---

## 🔧 Changes Made

### 1. `backend/routes/debate.py`
**ALWAYS selects voice_id based on gender:**
```python
# Select voice based on gender
if gender == "Woman":
    candidates = [FEMALE_1, FEMALE_2]
else:  # Man
    candidates = [MALE_1, MALE_2]

voice_id = random.choice(candidates)
```

### 2. `backend/services/tts_hybrid.py`
**Forces ElevenLabs when voice_id is provided:**
```python
# If voice_id is provided, always use ElevenLabs
if voice_id is not None:
    should_use_premium = True
    logger.info(f"Voice ID provided, forcing ElevenLabs TTS")
```

---

## ✅ Test Results

**Voice Selection Logic:** ✅ WORKING
```
✅ Male gender → Male voice_id (pNInz6obpgDQGcFmaJgB or nPczCjzI2devNBz1zQrb)
✅ Female gender → Female voice_id (EXAVITQu4vr4xnSDxMaL or FGY2WhTYpPnrIDTdsKH5)
✅ voice_id provided → Forces ElevenLabs usage
✅ ElevenLabs fails → Falls back to Piper with correct gender
```

**Current Situation:**
- ⚠️ **ElevenLabs Credits:** Only 53 remaining (need 60+ per request)
- ✅ **Fallback Working:** System falls back to Piper correctly
- ✅ **Piper Gender Selection:** Uses correct models (lessac=male, amy=female)

---

## 🎯 How It Works Now

### Debate Mode Flow:

1. **User selects gender** for each debater (Man/Woman)
2. **Frontend sends gender** to backend
3. **Backend selects voice_id** based on gender:
   - Man → `pNInz6obpgDQGcFmaJgB` or `nPczCjzI2devNBz1zQrb`
   - Woman → `EXAVITQu4vr4xnSDxMaL` or `FGY2WhTYpPnrIDTdsKH5`
4. **Hybrid TTS sees voice_id** → Forces ElevenLabs
5. **ElevenLabs API called** with selected voice_id
6. **If ElevenLabs fails** (out of credits):
   - Falls back to Piper
   - Uses gender parameter to select model:
     - Man → `en_US-lessac-medium.onnx` (deep male voice)
     - Woman → `en_US-amy-medium.onnx` (higher female voice)

---

## 🧪 Testing

### Test in Browser:

1. **Go to Debate mode**
2. **Upload 2 images**
3. **Set genders:**
   - Debater A: 👨 Man
   - Debater B: 👩 Woman
4. **Start debate**
5. **Check backend logs:**

**Expected Logs:**
```
=== DEBATE STEP START ===
Speaker: A
Gender: Man
[DEBATE TTS] Speaker A - Selected voice ID: pNInz6obpgDQGcFmaJgB for gender: Man
Voice ID provided (pNInz6obpgDQGcFmaJgB), forcing ElevenLabs TTS
Using ElevenLabs TTS (premium) for XX chars
=== ElevenLabs TTS called ===
Voice ID parameter: pNInz6obpgDQGcFmaJgB

=== DEBATE STEP START ===
Speaker: B
Gender: Woman
[DEBATE TTS] Speaker B - Selected voice ID: EXAVITQu4vr4xnSDxMaL for gender: Woman
Voice ID provided (EXAVITQu4vr4xnSDxMaL), forcing ElevenLabs TTS
Using ElevenLabs TTS (premium) for XX chars
=== ElevenLabs TTS called ===
Voice ID parameter: EXAVITQu4vr4xnSDxMaL
```

**If Out of Credits:**
```
ElevenLabs TTS failed: ... quota ... Falling back to Piper.
=== Piper TTS called with gender: Man ===
Selected model for gender 'Man': en_US-lessac-medium.onnx

ElevenLabs TTS failed: ... quota ... Falling back to Piper.
=== Piper TTS called with gender: Woman ===
Selected model for gender 'Woman': en_US-amy-medium.onnx
```

---

## 💰 ElevenLabs Credits Issue

**Current Status:**
- Credits Remaining: **53**
- Credits Per Request: **~60-80** (depends on text length)
- **Result:** Not enough credits for ElevenLabs

**Solutions:**

### Option 1: Add More Credits
- Go to ElevenLabs dashboard
- Purchase more credits
- System will automatically use ElevenLabs

### Option 2: Use Piper (Current Fallback)
- System automatically falls back to Piper
- Uses gender-based voice selection:
  - Man → Deep male voice (lessac)
  - Woman → Higher female voice (amy)
- **Voices ARE different** (just not as high quality as ElevenLabs)

### Option 3: Shorter Text
- Reduce debate response length
- Shorter text = fewer credits per request
- Modify system prompt to generate shorter responses

---

## 🎯 Voice Characteristics

### ElevenLabs (When Credits Available):

**Male Voices:**
- `pNInz6obpgDQGcFmaJgB` - Natural male voice
- `nPczCjzI2devNBz1zQrb` - Alternative male voice

**Female Voices:**
- `EXAVITQu4vr4xnSDxMaL` - Natural female voice
- `FGY2WhTYpPnrIDTdsKH5` - Alternative female voice

### Piper (Fallback):

**Male Voice:**
- `en_US-lessac-medium.onnx`
- Deeper pitch, masculine tone
- More bass

**Female Voice:**
- `en_US-amy-medium.onnx`
- Higher pitch, feminine tone
- Softer quality

---

## ✅ Summary

**Voice Selection Logic:** ✅ FIXED AND WORKING

The system now:
1. ✅ Correctly selects voice_id based on gender
2. ✅ Forces ElevenLabs when voice_id is provided
3. ✅ Falls back to Piper with correct gender if ElevenLabs fails
4. ✅ Uses different voices for male vs female

**Current Limitation:**
- ⚠️ Out of ElevenLabs credits (53 remaining, need 60+)
- ✅ System falls back to Piper automatically
- ✅ Piper uses different voices for male vs female

**To hear ElevenLabs voices:**
- Add more credits to your ElevenLabs account
- OR reduce text length to use fewer credits per request

**To verify Piper voices are different:**
- Test debate mode
- Listen carefully to both debaters
- Male voice should be deeper
- Female voice should be higher
- If they sound the same, check backend logs to see which models are being used

---

## 🚀 Next Steps

1. **Test in browser** with debate mode
2. **Check backend logs** to see voice selection
3. **Listen to voices** - should be different (even with Piper)
4. **Add ElevenLabs credits** if you want higher quality voices
5. **Report back** with logs if voices still sound the same

**The voice selection logic is now working correctly!** 🎊
