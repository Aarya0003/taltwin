"""
Test debate mode with ElevenLabs voice selection based on gender
"""
import sys
sys.path.insert(0, 'backend')

from dotenv import load_dotenv
load_dotenv('backend/.env')

import os
from services.tts_hybrid import generate_speech_hybrid
from pathlib import Path

print("=" * 70)
print("DEBATE MODE - ELEVENLABS VOICE SELECTION TEST")
print("=" * 70)

# Get voice IDs from environment
male_voice_1 = os.getenv('ELEVEN_VOICE_ID_MALE_1')
male_voice_2 = os.getenv('ELEVEN_VOICE_ID_MALE_2')
female_voice_1 = os.getenv('ELEVEN_VOICE_ID_FEMALE_1')
female_voice_2 = os.getenv('ELEVEN_VOICE_ID_FEMALE_2')

print("\nConfigured Voice IDs:")
print(f"Male 1: {male_voice_1}")
print(f"Male 2: {male_voice_2}")
print(f"Female 1: {female_voice_1}")
print(f"Female 2: {female_voice_2}")

# Test 1: Debater A with Male voice
print("\n" + "=" * 70)
print("[TEST 1] Debater A - Male Voice (ElevenLabs)")
print("=" * 70)
print(f"Using voice_id: {male_voice_1}")
print(f"Gender: Man")
print(f"use_premium: False (but voice_id provided, so should use ElevenLabs)")

try:
    audio_path = generate_speech_hybrid(
        text="I believe artificial intelligence will revolutionize our world.",
        gender="Man",
        use_premium=False,  # Even though False, voice_id should force ElevenLabs
        voice_id=male_voice_1
    )
    print(f"✅ SUCCESS! Generated: {Path(audio_path).name}")
    print(f"   File type: {Path(audio_path).suffix}")
    if Path(audio_path).suffix == '.mp3':
        print(f"   ✓ Correctly used ElevenLabs (MP3 format)")
    else:
        print(f"   ✗ Used Piper instead (WAV format)")
except Exception as e:
    print(f"❌ FAILED: {e}")

# Test 2: Debater B with Female voice
print("\n" + "=" * 70)
print("[TEST 2] Debater B - Female Voice (ElevenLabs)")
print("=" * 70)
print(f"Using voice_id: {female_voice_1}")
print(f"Gender: Woman")
print(f"use_premium: False (but voice_id provided, so should use ElevenLabs)")

try:
    audio_path = generate_speech_hybrid(
        text="I disagree. We must be cautious about the risks of AI.",
        gender="Woman",
        use_premium=False,  # Even though False, voice_id should force ElevenLabs
        voice_id=female_voice_1
    )
    print(f"✅ SUCCESS! Generated: {Path(audio_path).name}")
    print(f"   File type: {Path(audio_path).suffix}")
    if Path(audio_path).suffix == '.mp3':
        print(f"   ✓ Correctly used ElevenLabs (MP3 format)")
    else:
        print(f"   ✗ Used Piper instead (WAV format)")
except Exception as e:
    print(f"❌ FAILED: {e}")

print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)
print("\nEXPECTED RESULTS:")
print("✅ Both tests should generate MP3 files (ElevenLabs)")
print("✅ Male voice should use male voice_id")
print("✅ Female voice should use female voice_id")
print("✅ Voices should sound different")
print("\nNOTE: If ElevenLabs fails (out of credits), it will fallback to Piper")
