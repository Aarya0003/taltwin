# Gender Voice Testing Guide

## ✅ System Status

Both male and female Piper voices are working correctly in the backend!

**Test Results:**
- ✅ Male voice (en_US-lessac-medium.onnx) - Working
- ✅ Female voice (en_US-amy-medium.onnx) - Working

---

## 🔍 How to Test

### Method 1: Browser Testing (Recommended)

1. **Open Frontend** in browser
2. **Open Browser Console** (F12 → Console tab)
3. **Go to AI Assistant Mode**
4. **Test Male Voice:**
   - Select "👨 Man" from dropdown
   - Toggle OFF (🎤 Standard Voice - Piper)
   - Type: "Hello, this is a test"
   - Send message
   - **Check console**: Should see `Sending message with gender: Man, premium: false`
   - **Listen to audio**: Should hear male voice

5. **Test Female Voice:**
   - Select "👩 Woman" from dropdown
   - Toggle OFF (🎤 Standard Voice - Piper)
   - Type: "Hello, this is a test"
   - Send message
   - **Check console**: Should see `Sending message with gender: Woman, premium: false`
   - **Listen to audio**: Should hear female voice

6. **Compare**: The voices should sound noticeably different!

---

### Method 2: Backend Logs

While testing in browser, watch the backend terminal for logs:

**Expected logs for Male voice:**
```
INFO: === Hybrid TTS called ===
INFO: Gender: Man, Use Premium: False, Voice ID: None
INFO: Using Piper TTS (local) for XX chars, gender: Man
INFO: === Piper TTS called with gender: Man ===
INFO: Selected model for gender 'Man': en_US-lessac-medium.onnx
INFO: Piper TTS completed successfully
```

**Expected logs for Female voice:**
```
INFO: === Hybrid TTS called ===
INFO: Gender: Woman, Use Premium: False, Voice ID: None
INFO: Using Piper TTS (local) for XX chars, gender: Woman
INFO: === Piper TTS called with gender: Woman ===
INFO: Selected model for gender 'Woman': en_US-amy-medium.onnx
INFO: Piper TTS completed successfully
```

---

### Method 3: Direct Audio File Testing

The test script already generated two audio files:

1. **Navigate to:** `backend/assets/audio/`
2. **Find files:**
   - `piper_fe9910e25c164b6db8c671279e0760e.wav` (Male voice)
   - `piper_c16e87d465c34d2f9645ec5b1a1eeb84.wav` (Female voice)
3. **Play both files** and compare

Or run the test script again:
```bash
python test_gender_voices.py
```

---

## 🎯 What to Listen For

### Male Voice (lessac):
- Deeper pitch
- Masculine tone
- More bass in voice
- Sounds like an adult male

### Female Voice (amy):
- Higher pitch
- Feminine tone
- Lighter, softer quality
- Sounds like an adult female

---

## 🐛 Troubleshooting

### Issue: "Only female voice is playing"

**Possible causes:**

1. **Gender dropdown not changing:**
   - Check if dropdown is actually changing value
   - Look at browser console for `Sending message with gender: ...`
   - Should alternate between "Man" and "Woman"

2. **Browser caching audio:**
   - Hard refresh page (Ctrl+Shift+R)
   - Clear browser cache
   - Try in incognito/private window

3. **Frontend not sending gender parameter:**
   - Check browser console logs
   - Should see: `Sending message with gender: Man` or `Woman`
   - If always showing same gender, dropdown might not be working

4. **Backend not receiving gender:**
   - Check backend terminal logs
   - Should see: `Gender: Man` or `Gender: Woman`
   - If always same, frontend not sending correctly

5. **Model files issue:**
   - Verify both models exist:
     ```bash
     ls backend/assets/models/piper/
     ```
   - Should see:
     - `en_US-lessac-medium.onnx` (male)
     - `en_US-amy-medium.onnx` (female)

---

## 🔧 Debug Steps

### Step 1: Verify Models Exist
```bash
cd backend/assets/models/piper
ls *.onnx
```

Expected output:
```
en_US-amy-medium.onnx
en_US-lessac-medium.onnx
```

### Step 2: Test Models Directly
```bash
# Test male voice
echo "This is a male voice test." | piper --model backend/assets/models/piper/en_US-lessac-medium.onnx --output_file test_male.wav

# Test female voice
echo "This is a female voice test." | piper --model backend/assets/models/piper/en_US-amy-medium.onnx --output_file test_female.wav
```

Play both files and verify they sound different.

### Step 3: Check Frontend State
In browser console, type:
```javascript
// This won't work directly, but you can add this to the component temporarily
console.log('Current gender:', gender);
```

### Step 4: Check Backend Logs
Look for these specific lines in backend terminal:
```
=== Piper TTS called with gender: Man ===
Selected model for gender 'Man': en_US-lessac-medium.onnx
```

or

```
=== Piper TTS called with gender: Woman ===
Selected model for gender 'Woman': en_US-amy-medium.onnx
```

---

## ✅ Verification Checklist

- [ ] Both .onnx model files exist in `backend/assets/models/piper/`
- [ ] Backend server is running (http://localhost:8000)
- [ ] Frontend is open in browser
- [ ] Browser console is open (F12)
- [ ] Gender dropdown is visible and clickable
- [ ] Can select both "👨 Man" and "👩 Woman"
- [ ] Console shows correct gender when sending message
- [ ] Backend logs show correct model being selected
- [ ] Audio plays with noticeably different voices

---

## 🎬 Test Scenario

**Complete test flow:**

1. **Refresh browser** (Ctrl+R)
2. **Open console** (F12)
3. **Go to AI Assistant mode**
4. **Select "👨 Man"**
5. **Type:** "My name is John"
6. **Send** and listen → Should hear male voice
7. **Check console:** `Sending message with gender: Man`
8. **Check backend:** `Selected model for gender 'Man': en_US-lessac-medium.onnx`
9. **Select "👩 Woman"**
10. **Type:** "My name is Jane"
11. **Send** and listen → Should hear female voice
12. **Check console:** `Sending message with gender: Woman`
13. **Check backend:** `Selected model for gender 'Woman': en_US-amy-medium.onnx`

**Result:** Two different voices should be clearly audible!

---

## 📊 Expected Behavior

| Gender Selection | Model Used | Voice Characteristics |
|-----------------|------------|----------------------|
| 👨 Man | en_US-lessac-medium.onnx | Deep, masculine, bass-heavy |
| 👩 Woman | en_US-amy-medium.onnx | High, feminine, soft |

---

## 💡 Tips

- **Listen carefully**: The difference is subtle but noticeable
- **Use headphones**: Better audio quality helps distinguish voices
- **Test with same text**: Use identical text for both to compare fairly
- **Check file sizes**: Generated audio files should be similar size
- **Volume**: Ensure system volume is adequate

---

## 🚀 Next Steps

If voices are working correctly:
1. ✅ Test in Parent mode (should work identically)
2. ✅ Test in Debate mode (each debater can have different gender)
3. ✅ Test with Premium toggle ON (ElevenLabs voices)
4. ✅ Test voice chat (microphone input)

---

**The system is configured correctly. Follow the testing steps above to verify both voices are working!** 🎊
