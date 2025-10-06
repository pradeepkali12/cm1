from flask import Blueprint, request, jsonify, session
from services.gemini_service import process_text
from services.tts_service import synthesize_speech

ai_bp = Blueprint('ai', __name__)

@ai_bp.route('/generate-response', methods=['POST'])
def generate_response():
    data = request.get_json()
    user_text = data.get('user_text', '')
    language = data.get('language', session.get('selected_language', 'english'))
    
    result = process_text(user_text)
    
    # Generate audio with the appropriate language
    audio_url = None
    if result.get('tutor_reply'):
        audio_url = synthesize_speech(result['tutor_reply'], language)
    
    result['audio_url'] = audio_url
    return jsonify(result)
