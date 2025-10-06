import os
from dotenv import load_dotenv
load_dotenv()

GROQ_API_KEY = os.getenv('GROQ_API_KEY')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
MURF_API_KEY = os.getenv('MURF_API_KEY')
MURF_API_URL = os.getenv('MURF_API_URL', 'https://api.murf.ai/v1/speech/generate')
TTS_METHOD = os.getenv('TTS_METHOD', 'gtts')  # Default to free gTTS
