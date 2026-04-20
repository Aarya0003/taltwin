# 🎯 Debate Mode Voice Selection - Testing Guide

## ✅ Status

**Backend:** All tests PASS - Voice selection working correctly
**Frontend:** Enhanced logging added
**Server:** Running with comprehensive logging

---

## 🧪 How to Test Debate Mode

### Step 1: Open Browser Tools
1. Open frontend in browser
2. Press **F12** → Go to **Console** tab
3. Keep backend terminal visible

### Step 2: Setup Debate
1. Click **"⚔️ Debate"** mode
2. **Upload Debater A image** (any face photo)
3. **Upload Debater B image** (any face photo)
4. **Select genders:**
   - Debater A: **👨 Man** (or 👩 Woman)
   - Debater B: **👩 Woman** (or 👨 Man)
5. **Toggle:** OFF (🎤 Standard Voice - Piper)
6. **Topic:** "AI will replace human jobs"
7. **Rounds:** 2
8. Click **"Start Debate"**

### Step 3: Watch the Logs

**Browser Console - Expected Output:**
```
========================================
DEBATE STEP - Speaker A
Gender: Man
Premium TTS: false
========================================

========================================
DEBATE STEP - Speaker B
Gender: Woman
Premium TTS: false
========================================
```

**Backend Terminal - Expected Output:**
```
======================================================================
=== DEBATE STEP START ===
Speaker: A
Round: 1
Gender: Man
Premium TTS: False
======================================================================
[DEBATE TTS] Speaker A - Using Piper with gender: Man
[DEBATE TTS] Speaker A - Calling generate_speech_hybrid(gender=Man, use_premium=False, voice_id=None)
=== Hybrid TTS called ===
Gender: Man, Use Premium: False, Voice ID: None
Using Piper TTS (local) for XX chars, gender: Man
=== Piper TTS called with gender: Man ===
Selected model for gender 'Man': en_US-lessac-medium.onnx
Model path: C:\...\en_US-lessac-medium.onnx
Piper TTS completed successfully
[DEBATE TTS] Speaker A - Generated audio: /assets/audio/piper_xxx.wav

======================================================================
=== DEBATE STEP START ===
Speaker: B
Round: 1
Gender: Woman
Premium TTS: False
======================================================================
[DEBATE TTS] Speaker B - Using Piper with gender: Woman
[DEBATE TTS] Speaker B - Calling generate_speech_hybrid(gender=Woman, use_premium=False, voice_id=None)
=== Hybrid TTS called ===
Gender: Woman, Use Premium: False, Voice ID: None
Using Piper TTS (local) for XX chars, gender: Woman
=== Piper TTS called with gender: Woman ===
Selected model for gender 'Woman': en_US-amy-medium.onnx
Model path: C:\...\en_US-amy-medium.onnx
Piper TTS completed successfully
[DEBATE TTS] Speaker B - Generated audio: /assets/audio/piper_yyy.wav
```

### Step 4: Listen to Voices

**Debater A (Man):**
- Should hear **deep male voice**
- Uses `en_US-lessac-medium.onnx`
- Masculine tone, more bass

**Debater B (Woman):**
- Should hear **higher female voice**
- Uses `en_US-amy-medium.onnx`
- Feminine tone, softer quality

**Voices should be clearly different!**

---

## 🔍 Debugging Checklist

### Issue: Both debaters sound the same

**Check 1: Browser Console**
```
Look for: "Gender: Man" and "Gender: Woman"
Should be different for each debater
If same → Gender dropdown not working
```

**Check 2: Backend Terminal**
```
Look for: "Speaker: A" with "Gender: Man"
Look for: "Speaker: B" with "Gender: Woman"
Should match frontend selection
If same → Frontend not sending correctly
```

**Check 3: Model Selection**
```
Look for: "Selected model for gender 'Man': en_US-lessac-medium.onnx"
Look for: "Selected model for gender 'Woman': en_US-amy-medium.onnx"
Should be different models
If same model → Backend issue
```

**Check 4: Audio Files**
```
Look for: "Generated audio: /assets/audio/piper_xxx.wav"
Two different filenames should be generated
Check backend/assets/audio/ folder
Play both files to compare
```

---

## 🎯 Test Scenarios

### Scenario 1: Man vs Woman (Piper)
- Debater A: 👨 Man
- Debater B: 👩 Woman
- Toggle: OFF (Piper)
- **Expected:** Deep male voice vs higher female voice

### Scenario 2: Woman vs Man (Piper)
- Debater A: 👩 Woman
- Debater B: 👨 Man
- Toggle: OFF (Piper)
- **Expected:** Higher female voice vs deep male voice

### Scenario 3: Man vs Man (Piper)
- Debater A: 👨 Man
- Debater B: 👨 Man
- Toggle: OFF (Piper)
- **Expected:** Both use same male voice (this is correct!)

### Scenario 4: Woman vs Woman (Piper)
- Debater A: 👩 Woman
- Debater B: 👩 Woman
- Toggle: OFF (Piper)
- **Expected:** Both use same female voice (this is correct!)

### Scenario 5: Premium Voice (ElevenLabs)
- Debater A: 👨 Man
- Debater B: 👩 Woman
- Toggle: ON (ElevenLabs)
- **Expected:** Different ElevenLabs voices
- **Note:** May fallback to Piper if out of credits

---

## 📊 Complete Log Trace Example

**For Debater A (Male) → Debater B (Female):**

```
FRONTEND CONSOLE:
  ========================================
  DEBATE STEP - Speaker A
  Gender: Man
  Premium TTS: false
  ========================================
  
  ========================================
  DEBATE STEP - Speaker B
  Gender: Woman
  Premium TTS: false
  ========================================

BACKEND TERMINAL:
  ======================================================================
  === DEBATE STEP START ===
  Speaker: A
  Round: 1
  Gender: Man
  Premium TTS: False
  ======================================================================
  [DEBATE TTS] Speaker A - Using Piper with gender: Man
  === Piper TTS called with gender: Man ===
  Selected model for gender 'Man': en_US-lessac-medium.onnx
  Piper TTS completed successfully
  
  ======================================================================
  === DEBATE STEP START ===
  Speaker: B
  Round: 1
  Gender: Woman
  Premium TTS: False
  ======================================================================
  [DEBATE TTS] Speaker B - Using Piper with gender: Woman
  === Piper TTS called with gender: Woman ===
  Selected model for gender 'Woman': en_US-amy-medium.onnx
  Piper TTS completed successfully
```

---

## ✅ What Should Happen

1. **Frontend sends correct gender** for each debater
2. **Backend receives correct gender** for each debater
3. **Correct model selected** based on gender
4. **Different audio files generated** for each debater
5. **Voices sound different** when played

---

## 🐛 Common Issues

### Issue: "Both debaters use female voice"

**Possible Causes:**

1. **Gender dropdown not changing:**
   - Check if dropdown value actually changes
   - Look at browser console logs
   - Should show different genders for A and B

2. **Frontend sending same gender:**
   - Check browser console
   - Should see different gender values
   - If same → Dropdown state not updating

3. **Backend receiving same gender:**
   - Check backend terminal
   - Should see different gender values
   - If same → Frontend not sending correctly

4. **Same model being selected:**
   - Check backend terminal
   - Should see different model files
   - If same → Backend logic issue

5. **Browser caching audio:**
   - Hard refresh (Ctrl+Shift+R)
   - Clear browser cache
   - Try incognito mode

---

## 🎬 Step-by-Step Verification

1. ✅ Backend server running
2. ✅ Frontend open in browser
3. ✅ Browser console open (F12)
4. ✅ Backend terminal visible
5. ✅ Upload two images
6. ✅ Set different genders (Man vs Woman)
7. ✅ Start debate
8. ✅ Check browser console for gender values
9. ✅ Check backend terminal for model selection
10. ✅ Listen to both debaters
11. ✅ Voices should be different

---

## 📝 What to Report

If voices are still the same, provide:

1. **Browser console output** (copy all logs)
2. **Backend terminal output** (copy all logs)
3. **Gender selections** (what you selected for A and B)
4. **Audio file names** (from backend logs)
5. **What you hear** (both same voice? which voice?)

---

## 🚀 Expected Result

**When working correctly:**
- ✅ Browser console shows different genders
- ✅ Backend logs show different genders
- ✅ Backend logs show different models
- ✅ Different audio files generated
- ✅ Voices sound noticeably different
- ✅ Male voice is deeper
- ✅ Female voice is higher

---

## 💡 Quick Test

**Fastest way to verify:**

1. Open debate mode
2. Upload any two images
3. Set A=Man, B=Woman
4. Start debate
5. **Listen carefully** - voices should be different!
6. If same → Check logs as described above

---

**The backend is working correctly. The logs will show exactly what's happening at each step!** 🎊
