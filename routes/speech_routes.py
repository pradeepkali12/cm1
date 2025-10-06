from flask import Blueprint, request, jsonify, session
from services.whisper_service import transcribe_audio

speech_bp = Blueprint('speech', __name__)

@speech_bp.route('/speech-input', methods=['POST'])
def speech_input():
    """Transcribe audio with multi-language support"""
    audio = request.files.get('audio')
    if not audio:
        return jsonify({'error': 'No audio uploaded'}), 400
    
    # Get language from request or session
    language = request.form.get('language')
    if not language and 'selected_language' in session:
        language = session.get('selected_language', 'english')
    else:
        language = language or 'english'
    
    # Transcribe with language support
    text = transcribe_audio(audio, language)
    
    return jsonify({
        'transcribed_text': text,
        'language': language
    })

@speech_bp.route('/transcribe', methods=['POST'])
def transcribe():
    """Direct transcription endpoint with language parameter"""
    if 'audio' not in request.files:
        return jsonify({'success': False, 'error': 'Audio file required'}), 400
    
    audio_file = request.files['audio']
    language = request.form.get('language', 'english')
    
    # Transcribe audio
    transcribed_text = transcribe_audio(audio_file, language)
    
    if transcribed_text.startswith('Error:'):
        return jsonify({'success': False, 'error': transcribed_text}), 500
    
    return jsonify({
        'success': True,
        'text': transcribed_text,
        'language': language
    })
