from flask import Blueprint, request, jsonify, session
from learning_content import get_learning_content, get_questions_by_type
from services.gemini_service import evaluate_pronunciation, evaluate_grammar
from services.tts_service import synthesize_speech
from database import (save_progress, update_user_level, save_user_response_extended,
                      update_user_stats, unlock_chat_mode, check_level_completion,
                      get_user_stats)
import random

learning_bp = Blueprint('learning', __name__)

@learning_bp.route('/start-learning', methods=['POST'])
def start_learning():
    """Start learning session"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    data = request.get_json()
    language = data.get('language', session.get('selected_language', 'english'))
    level_type = data.get('level_type', 'letter')
    
    content = get_learning_content(language, level_type)
    
    if not content:
        return jsonify({'success': False, 'error': 'Invalid language or level'}), 400
    
    return jsonify({
        'success': True,
        'language': language,
        'level_type': level_type,
        'content': content
    })

@learning_bp.route('/get-question', methods=['POST'])
def get_question():
    """Get a random question for practice"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    data = request.get_json()
    language = data.get('language', session.get('selected_language', 'english'))
    question_type = data.get('type')  # letter, word, or sentence
    
    questions = get_questions_by_type(language, question_type)
    
    if not questions:
        return jsonify({'success': False, 'error': 'No questions available'}), 404
    
    question = random.choice(questions)
    
    # Generate audio for the question in the target language
    audio_url = None
    if question.get('expected'):
        audio_url = synthesize_speech(question['expected'], language)
    
    question['audio_url'] = audio_url
    
    return jsonify({
        'success': True,
        'question': question
    })

@learning_bp.route('/evaluate-response', methods=['POST'])
def evaluate_response():
    """Evaluate user's spoken/written response with adaptive remediation"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    data = request.get_json()
    user_answer = data.get('user_answer', '')
    expected_answer = data.get('expected_answer', '')
    language = data.get('language', session.get('selected_language', 'english'))
    level_type = data.get('level_type', 'word')
    question_id = data.get('question_id', 0)
    
    # Use Gemini to evaluate
    if level_type in ['letter', 'word']:
        result = evaluate_pronunciation(user_answer, expected_answer, language)
    else:  # sentence
        result = evaluate_grammar(user_answer, expected_answer, language)
    
    score = result.get('score', 0)
    is_correct = 1 if score >= 7.0 else 0
    needs_remediation = 1 if score < 5.0 else 0
    
    # Generate audio feedback in the target language
    feedback_audio = None
    letter_by_letter_audio = []
    
    if result.get('corrected_sentence') or result.get('suggestions'):
        feedback_text = result.get('suggestions', result.get('feedback', ''))
        if feedback_text:
            feedback_audio = synthesize_speech(feedback_text, language)
    
    # If score below 5, provide letter-by-letter pronunciation
    if needs_remediation and expected_answer:
        letters = list(expected_answer)
        for letter in letters:
            if letter.strip():  # Skip empty spaces
                letter_audio = synthesize_speech(letter, language)
                letter_by_letter_audio.append({
                    'letter': letter,
                    'audio_url': letter_audio
                })
    
    # Save response to database with extended info
    save_user_response_extended(
        session['user_id'],
        question_id,
        language,
        level_type,
        user_answer,
        is_correct,
        score,
        result.get('feedback', ''),
        needs_remediation
    )
    
    # Update user stats (consecutive correct answers)
    update_user_stats(session['user_id'], is_correct)
    
    # Check if user should advance level (3 correct in a row)
    should_advance = check_level_completion(session['user_id'], language, level_type)
    next_level = None
    
    if should_advance:
        if level_type == 'letter':
            next_level = 'word'
            update_user_level(session['user_id'], 'word')
            session['current_level'] = 'word'
        elif level_type == 'word':
            next_level = 'sentence'
            update_user_level(session['user_id'], 'sentence')
            session['current_level'] = 'sentence'
        elif level_type == 'sentence':
            # All levels completed - unlock chat mode!
            unlock_chat_mode(session['user_id'])
            session['chat_unlocked'] = True
            next_level = 'chat'
    
    result['feedback_audio'] = feedback_audio
    result['needs_remediation'] = needs_remediation
    result['letter_by_letter'] = letter_by_letter_audio if needs_remediation else []
    result['should_advance'] = should_advance
    result['next_level'] = next_level
    
    return jsonify({
        'success': True,
        'result': result
    })

@learning_bp.route('/complete-level', methods=['POST'])
def complete_level():
    """Complete a learning level and save progress"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    data = request.get_json()
    language = data.get('language', session.get('selected_language', 'english'))
    level_type = data.get('level_type', 'letter')
    score = data.get('score', 0)
    accuracy = data.get('accuracy', 0)
    
    # Save progress
    completed = 1 if accuracy >= 80 else 0
    save_progress(session['user_id'], language, level_type, score, accuracy, completed)
    
    # Update user level if passed
    next_level = None
    if completed:
        if level_type == 'letter':
            next_level = 'word'
        elif level_type == 'word':
            next_level = 'sentence'
        
        if next_level:
            update_user_level(session['user_id'], next_level)
            session['current_level'] = next_level
    
    return jsonify({
        'success': True,
        'completed': bool(completed),
        'next_level': next_level,
        'score': score,
        'accuracy': accuracy
    })

@learning_bp.route('/assessment', methods=['POST'])
def assessment():
    """Get 6-10 questions for level assessment"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    data = request.get_json()
    language = data.get('language', session.get('selected_language', 'english'))
    level_type = data.get('level_type', 'letter')
    
    # Get questions based on level
    all_questions = get_questions_by_type(language, level_type)
    
    # Select 6-10 random questions
    num_questions = min(10, len(all_questions))
    selected_questions = random.sample(all_questions, num_questions)
    
    return jsonify({
        'success': True,
        'questions': selected_questions,
        'total': len(selected_questions)
    })

@learning_bp.route('/level-info', methods=['GET'])
def level_info():
    """Get current level information"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    language = session.get('selected_language', 'english')
    current_level = session.get('current_level', 'letter')
    
    level_descriptions = {
        'letter': {
            'title': 'Letter Level',
            'description': 'Learn individual letters and their pronunciation',
            'unlock_next': 'Complete with 80% accuracy to unlock Word Level'
        },
        'word': {
            'title': 'Word Level',
            'description': 'Learn common words and vocabulary',
            'unlock_next': 'Complete with 80% accuracy to unlock Sentence Level'
        },
        'sentence': {
            'title': 'Sentence Level',
            'description': 'Practice complete sentences and grammar',
            'unlock_next': 'Master sentences to advance to conversation'
        }
    }
    
    return jsonify({
        'success': True,
        'language': language,
        'current_level': current_level,
        'info': level_descriptions.get(current_level, {})
    })

@learning_bp.route('/user-stats', methods=['GET'])
def user_stats():
    """Get detailed user statistics and progress"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    stats = get_user_stats(session['user_id'])
    
    if not stats:
        return jsonify({'success': False, 'error': 'User not found'}), 404
    
    return jsonify({
        'success': True,
        'stats': stats
    })

@learning_bp.route('/add-practice-questions', methods=['POST'])
def add_practice_questions():
    """Generate additional practice questions for struggling students"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    data = request.get_json()
    language = data.get('language', session.get('selected_language', 'english'))
    level_type = data.get('level_type', 'letter')
    num_questions = data.get('num_questions', 5)
    
    # Get questions and generate audio for each
    all_questions = get_questions_by_type(language, level_type)
    extra_questions = random.sample(all_questions, min(num_questions, len(all_questions)))
    
    # Add audio URLs to each question
    for question in extra_questions:
        if question.get('expected'):
            question['audio_url'] = synthesize_speech(question['expected'], language)
    
    return jsonify({
        'success': True,
        'questions': extra_questions,
        'message': f'Here are {len(extra_questions)} additional practice questions!'
    })
