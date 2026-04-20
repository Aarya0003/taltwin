"""
Quick test script for hybrid TTS system
"""
import sys
import os
sys.path.insert(0, 'backend')

# Load .env file
from dotenv import load_dotenv
load_dotenv('backend/.env')

from services.tts_hybrid import generate_speech_hybrid

print("Testing Hybrid TTS System")
print("=" * 50)
print(f"PIPER_BIN: {os.getenv('PIPER_BIN')}")
print(f"ELEVEN_API_KEY: {'Set' if os.getenv('ELEVEN_API_KEY') else 'Not set'}")
print("=" * 50)

# Test 1: Piper (default)
print("\n[Test 1] Piper TTS (local, free)")
try:
    audio_path = generate_speech_hybrid(
        text="Hello, this is a test using Piper local text to speech.",
        gender="Man",
        use_premium=False
    )
    print(f"✅ Success! Audio saved to: {audio_path}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 2: Piper with female voice
print("\n[Test 2] Piper TTS (female voice)")
try:
    audio_path = generate_speech_hybrid(
        text="Hello, this is a female voice test using Piper.",
        gender="Woman",
        use_premium=False
    )
    print(f"✅ Success! Audio saved to: {audio_path}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 3: ElevenLabs (premium)
print("\n[Test 3] ElevenLabs TTS (premium)")
try:
    audio_path = generate_speech_hybrid(
        text="Hello, this is a test using ElevenLabs premium voice.",
        gender="Man",
        use_premium=True
    )
    print(f"✅ Success! Audio saved to: {audio_path}")
except Exception as e:
    print(f"❌ Failed: {e}")

print("\n" + "=" * 50)
print("Testing complete!")
