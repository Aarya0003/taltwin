"""
Test script to verify male and female voices work correctly
"""
import sys
sys.path.insert(0, 'backend')

from dotenv import load_dotenv
load_dotenv('backend/.env')

from services.tts_hybrid import generate_speech_hybrid

print("Testing Gender Voice Selection")
print("=" * 60)

# Test 1: Male voice with Piper
print("\n[Test 1] Male voice (Piper)")
try:
    audio_path = generate_speech_hybrid(
        text="This is a test of the male voice using Piper text to speech.",
        gender="Man",
        use_premium=False
    )
    print(f"✅ Success! Audio saved to: {audio_path}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 2: Female voice with Piper
print("\n[Test 2] Female voice (Piper)")
try:
    audio_path = generate_speech_hybrid(
        text="This is a test of the female voice using Piper text to speech.",
        gender="Woman",
        use_premium=False
    )
    print(f"✅ Success! Audio saved to: {audio_path}")
except Exception as e:
    print(f"❌ Failed: {e}")

print("\n" + "=" * 60)
print("Testing complete! Check the audio files to verify voices are different.")
print("\nTo play the audio files:")
print("1. Navigate to backend/assets/audio/")
print("2. Find the piper_*.wav files")
print("3. Play them to hear male vs female voices")
