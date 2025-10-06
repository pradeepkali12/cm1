import requests
import uuid
import os
from gtts import gTTS
from config import MURF_API_KEY, MURF_API_URL

# Language code mapping for gTTS
LANGUAGE_CODES = {
    'english': 'en',
    'hindi': 'hi',
    'tamil': 'ta'
}

def synthesize_speech(text, language='english'):
    """
    Generate speech from text using either Murf.ai TTS API or Google TTS (gTTS)
    Supports English, Hindi, and Tamil
    Returns the path to the generated audio file or None if failed
    """
    # Check which TTS method to use
    tts_method = os.getenv('TTS_METHOD', 'gtts').lower()
    
    if tts_method == 'murf' or tts_method == 'murf.ai':
        return synthesize_speech_murf(text, language)
    else:
        return synthesize_speech_gtts(text, language)

def synthesize_speech_gtts(text, language='english'):
    """
    Generate speech using Google Text-to-Speech (Free, no API key required)
    Supports multiple languages: English, Hindi, Tamil
    """
    try:
        # Get language code
        lang_code = LANGUAGE_CODES.get(language.lower(), 'en')
        
        # Generate unique filename
        audio_filename = f"audio_{language}_{uuid.uuid4().hex[:8]}.mp3"
        audio_path = os.path.join('static', 'audio', audio_filename)
        
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(audio_path), exist_ok=True)
        
        # Generate speech using gTTS with appropriate language
        tts = gTTS(text=text, lang=lang_code, slow=False)
        tts.save(audio_path)
        
        print(f"✅ Generated TTS audio with gTTS ({language}): {audio_filename}")
        
        # Return the URL path
        return f"/static/audio/{audio_filename}"
        
    except Exception as e:
        print(f"❌ Error generating speech with gTTS for {language}: {str(e)}")
        return None

def synthesize_speech_murf(text, language='english'):
    """
    Generate speech from text using Murf.ai TTS API (Premium quality)
    Supports multiple languages and voices
    """
    if not MURF_API_KEY or MURF_API_KEY == 'your_murf_api_key':
        print(f"⚠️ Warning: Murf.ai API key not configured, falling back to gTTS for {language}")
        return synthesize_speech_gtts(text, language)
    
    try:
        headers = {
            'Content-Type': 'application/json',
            'api-key': MURF_API_KEY
        }
        
        # Select appropriate voice based on language
        voice_map = {
            'english': 'en-US-wayne',
            'hindi': 'hi-IN-madhur',  # Murf.ai Hindi voice
            'tamil': 'ta-IN-valluvar'  # Murf.ai Tamil voice (if available)
        }
        
        voice_id = voice_map.get(language.lower(), 'en-US-wayne')
        
        # Murf.ai API payload structure
        payload = {
            "voiceId": voice_id,
            "style": "Conversational",
            "text": text,
            "rate": 0,
            "pitch": 0,
            "sampleRate": 48000,
            "format": "MP3",
            "channelType": "STEREO",
            "pronunciationDictionary": {},
            "encodeAsBase64": False
        }
        
        response = requests.post(MURF_API_URL, json=payload, headers=headers, timeout=30)
        
        if response.status_code == 200:
            # Save audio file
            audio_filename = f"audio_{language}_{uuid.uuid4().hex[:8]}.mp3"
            audio_path = os.path.join('static', 'audio', audio_filename)
            
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(audio_path), exist_ok=True)
            
            # Save the audio content
            with open(audio_path, 'wb') as f:
                f.write(response.content)
            
            print(f"✅ Generated TTS audio with Murf.ai ({language}): {audio_filename}")
            
            # Return the URL path
            return f"/static/audio/{audio_filename}"
        else:
            print(f"❌ Murf.ai API error for {language}: {response.status_code} - {response.text}")
            print(f"⚠️ Falling back to gTTS for {language}...")
            return synthesize_speech_gtts(text, language)
            
    except Exception as e:
        print(f"❌ Error generating speech with Murf.ai for {language}: {str(e)}")
        print(f"⚠️ Falling back to gTTS for {language}...")
        return synthesize_speech_gtts(text, language)
