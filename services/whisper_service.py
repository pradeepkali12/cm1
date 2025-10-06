import requests
from config import GROQ_API_KEY

# Language code mapping for Whisper
WHISPER_LANGUAGE_CODES = {
    'english': 'en',
    'hindi': 'hi',
    'tamil': 'ta'
}

def transcribe_audio(audio_file, language='english'):
    """
    Transcribe audio using Groq Whisper-Large-v3-Turbo API with multi-language support
    
    Args:
        audio_file: Audio file to transcribe
        language: Target language ('english', 'hindi', 'tamil')
    
    Returns:
        Transcribed text or error message
    """
    if not GROQ_API_KEY:
        return "Error: Groq API key not configured"
    
    try:
        # Get language code
        lang_code = WHISPER_LANGUAGE_CODES.get(language.lower(), 'en')
        
        # Groq API endpoint for Whisper
        url = "https://api.groq.com/openai/v1/audio/transcriptions"
        
        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}"
        }
        
        # Save the uploaded file temporarily
        temp_path = f"temp_{audio_file.filename}"
        audio_file.save(temp_path)
        
        # Send to Groq Whisper API with language parameter
        with open(temp_path, 'rb') as f:
            files = {
                'file': (audio_file.filename, f, audio_file.content_type),
            }
            data = {
                'model': 'whisper-large-v3-turbo',
                'language': lang_code,  # Specify target language
                'response_format': 'text'
            }
            
            response = requests.post(url, headers=headers, files=files, data=data, timeout=30)
        
        # Clean up temp file
        import os
        if os.path.exists(temp_path):
            os.remove(temp_path)
        
        if response.status_code == 200:
            return response.text
        else:
            print(f"Groq API error: {response.status_code} - {response.text}")
            return f"Error: {response.status_code}"
            
    except Exception as e:
        print(f"Error transcribing audio: {str(e)}")
        return f"Error: {str(e)}"
