"""
Complete test of voice selection flow from frontend to backend
"""
import sys
sys.path.insert(0, 'backend')

from dotenv import load_dotenv
load_dotenv('backend/.env')

import os

print("=" * 70)
print("VOICE SELECTION FLOW TEST")
print("=" * 70)

# Check environment variables
print("\n1. CHECKING ENVIRONMENT VARIABLES:")
print("-" * 70)
print(f"PIPER_BIN: {os.getenv('PIPER_BIN')}")
print(f"ELEVEN_API_KEY: {'Set' if os.getenv('ELEVEN_API_KEY') else 'NOT SET'}")
print(f"ELEVEN_VOICE_ID_MALE_1: {os.getenv('ELEVEN_VOICE_ID_MALE_1')}")
print(f"ELEVEN_VOICE_ID_MALE_2: {os.getenv('ELEVEN_VOICE_ID_MALE_2')}")
print(f"ELEVEN_VOICE_ID_FEMALE_1: {os.getenv('ELEVEN_VOICE_ID_FEMALE_1')}")
print(f"ELEVEN_VOICE_ID_FEMALE_2: {os.getenv('ELEVEN_VOICE_ID_FEMALE_2')}")

# Check Piper models
print("\n2. CHECKING PIPER MODELS:")
print("-" * 70)
from pathlib import Path
piper_dir = Path('backend/assets/models/piper')
models = list(piper_dir.glob('*.onnx'))
for model in models:
    print(f"  ✓ {model.name}")

# Test Piper voice selection
print("\n3. TESTING PIPER VOICE SELECTION:")
print("-" * 70)

from services.tts_piper import generate_speech_piper, PIPER_MODELS

print(f"Piper models configured:")
for gender, model in PIPER_MODELS.items():
    print(f"  {gender}: {model}")

print("\nTest 1: Male voice (Piper)")
try:
    audio_path = generate_speech_piper("This is a male voice test.", gender="Man")
    print(f"  ✅ Generated: {Path(audio_path).name}")
except Exception as e:
    print(f"  ❌ Failed: {e}")

print("\nTest 2: Female voice (Piper)")
try:
    audio_path = generate_speech_piper("This is a female voice test.", gender="Woman")
    print(f"  ✅ Generated: {Path(audio_path).name}")
except Exception as e:
    print(f"  ❌ Failed: {e}")

# Test Hybrid TTS
print("\n4. TESTING HYBRID TTS:")
print("-" * 70)

from services.tts_hybrid import generate_speech_hybrid

print("Test 3: Male voice via Hybrid (Piper)")
try:
    audio_path = generate_speech_hybrid(
        "This is a male voice through hybrid system.",
        gender="Man",
        use_premium=False
    )
    print(f"  ✅ Generated: {Path(audio_path).name}")
except Exception as e:
    print(f"  ❌ Failed: {e}")

print("\nTest 4: Female voice via Hybrid (Piper)")
try:
    audio_path = generate_speech_hybrid(
        "This is a female voice through hybrid system.",
        gender="Woman",
        use_premium=False
    )
    print(f"  ✅ Generated: {Path(audio_path).name}")
except Exception as e:
    print(f"  ❌ Failed: {e}")

# Test ElevenLabs voice selection
print("\n5. TESTING ELEVENLABS VOICE SELECTION:")
print("-" * 70)

if os.getenv('ELEVEN_API_KEY'):
    print("Test 5: Male voice via Hybrid (ElevenLabs)")
    try:
        male_voice_id = os.getenv('ELEVEN_VOICE_ID_MALE_1')
        audio_path = generate_speech_hybrid(
            "This is a male voice through ElevenLabs.",
            gender="Man",
            use_premium=True,
            voice_id=male_voice_id
        )
        print(f"  ✅ Generated: {Path(audio_path).name}")
    except Exception as e:
        print(f"  ❌ Failed: {e}")

    print("\nTest 6: Female voice via Hybrid (ElevenLabs)")
    try:
        female_voice_id = os.getenv('ELEVEN_VOICE_ID_FEMALE_1')
        audio_path = generate_speech_hybrid(
            "This is a female voice through ElevenLabs.",
            gender="Woman",
            use_premium=True,
            voice_id=female_voice_id
        )
        print(f"  ✅ Generated: {Path(audio_path).name}")
    except Exception as e:
        print(f"  ❌ Failed: {e}")
else:
    print("  ⚠️  ELEVEN_API_KEY not set, skipping ElevenLabs tests")

print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)
print("\nNEXT STEPS:")
print("1. Check backend/assets/audio/ for generated files")
print("2. Play the audio files to verify voices are different")
print("3. Test in browser with frontend")
print("4. Check backend logs when testing in browser")
