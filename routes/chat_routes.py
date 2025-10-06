"""
Chat Routes - Conversational practice mode
Unlocked after completing all learning levels
"""

from flask import Blueprint, request, jsonify, session
from services.chat_service import generate_chat_response, generate_chat_starter
from services.tts_service import synthesize_speech
from services.whisper_service import transcribe_audio

chat_bp = Blueprint('chat', __name__)

# Store conversation history in session (limited to last 10 messages)
def get_conversation_history():
    """Get conversation history from session"""
    if 'conversation_history' not in session:
        session['conversation_history'] = []
    return session['conversation_history']

def add_to_conversation_history(role, content):
    """Add message to conversation history"""
    history = get_conversation_history()
    history.append({'role': role, 'content': content})
    
    # Keep only last 10 messages
    if len(history) > 10:
        history = history[-10:]
    
    session['conversation_history'] = history
    session.modified = True

@chat_bp.route('/check-unlock', methods=['GET'])
def check_unlock():
    """Check if chat mode is unlocked for user"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    chat_unlocked = session.get('chat_unlocked', False)
    
    return jsonify({
        'success': True,
        'unlocked': chat_unlocked,
        'message': 'Chat mode unlocked!' if chat_unlocked else 'Complete all levels to unlock chat mode'
    })

@chat_bp.route('/start-conversation', methods=['POST'])
def start_conversation():
    """Start a new conversation"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    if not session.get('chat_unlocked', False):
        return jsonify({'success': False, 'error': 'Chat mode not unlocked'}), 403
    
    data = request.get_json()
    language = data.get('language', session.get('selected_language', 'english'))
    
    # Clear previous conversation
    session['conversation_history'] = []
    session.modified = True
    
    # Generate conversation starter
    starter = generate_chat_starter(language)
    
    # Add to history
    add_to_conversation_history('assistant', starter)
    
    # Generate audio for starter
    audio_url = synthesize_speech(starter, language)
    
    return jsonify({
        'success': True,
        'message': starter,
        'audio_url': audio_url,
        'language': language
    })

@chat_bp.route('/send-message', methods=['POST'])
def send_message():
    """Send message in conversation (text input)"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    if not session.get('chat_unlocked', False):
        return jsonify({'success': False, 'error': 'Chat mode not unlocked'}), 403
    
    data = request.get_json()
    user_message = data.get('message', '')
    language = data.get('language', session.get('selected_language', 'english'))
    
    if not user_message:
        return jsonify({'success': False, 'error': 'Message required'}), 400
    
    # Add user message to history
    add_to_conversation_history('user', user_message)
    
    # Generate response
    response_data = generate_chat_response(
        user_message,
        language,
        get_conversation_history()
    )
    
    if not response_data.get('success'):
        return jsonify(response_data), 500
    
    # Add assistant response to history
    add_to_conversation_history('assistant', response_data['response'])
    
    # Generate audio for response
    audio_url = synthesize_speech(response_data['response'], language)
    response_data['audio_url'] = audio_url
    
    # Generate audio for corrections if any
    if response_data.get('corrections'):
        correction_audio = []
        for correction in response_data['corrections']:
            correction_audio.append({
                'text': correction,
                'audio_url': synthesize_speech(correction, language)
            })
        response_data['correction_audio'] = correction_audio
    
    return jsonify(response_data)

@chat_bp.route('/send-voice', methods=['POST'])
def send_voice():
    """Send voice message in conversation (audio input)"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    if not session.get('chat_unlocked', False):
        return jsonify({'success': False, 'error': 'Chat mode not unlocked'}), 403
    
    if 'audio' not in request.files:
        return jsonify({'success': False, 'error': 'Audio file required'}), 400
    
    audio_file = request.files['audio']
    language = request.form.get('language', session.get('selected_language', 'english'))
    
    # Transcribe audio with language support
    transcribed_text = transcribe_audio(audio_file, language)
    
    if transcribed_text.startswith('Error:'):
        return jsonify({'success': False, 'error': transcribed_text}), 500
    
    # Add user message to history
    add_to_conversation_history('user', transcribed_text)
    
    # Generate response
    response_data = generate_chat_response(
        transcribed_text,
        language,
        get_conversation_history()
    )
    
    if not response_data.get('success'):
        return jsonify(response_data), 500
    
    # Add assistant response to history
    add_to_conversation_history('assistant', response_data['response'])
    
    # Generate audio for response
    audio_url = synthesize_speech(response_data['response'], language)
    response_data['audio_url'] = audio_url
    response_data['transcribed_text'] = transcribed_text
    
    # Generate audio for corrections if any
    if response_data.get('corrections'):
        correction_audio = []
        for correction in response_data['corrections']:
            correction_audio.append({
                'text': correction,
                'audio_url': synthesize_speech(correction, language)
            })
        response_data['correction_audio'] = correction_audio
    
    return jsonify(response_data)

@chat_bp.route('/conversation-history', methods=['GET'])
def conversation_history():
    """Get conversation history"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    history = get_conversation_history()
    
    return jsonify({
        'success': True,
        'history': history,
        'count': len(history)
    })

@chat_bp.route('/clear-conversation', methods=['POST'])
def clear_conversation():
    """Clear conversation history"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    session['conversation_history'] = []
    session.modified = True
    
    return jsonify({
        'success': True,
        'message': 'Conversation history cleared'
    })
