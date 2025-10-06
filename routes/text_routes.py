from flask import Blueprint, request, jsonify
from services.nlp_service import (
    analyze_text, 
    check_grammar, 
    extract_vocabulary,
    detect_level,
    analyze_sentiment,
    generate_exercises,
    compare_texts,
    detect_intent,
    get_personalized_feedback
)
from services.gemini_service import process_text

text_bp = Blueprint('text', __name__)

@text_bp.route('/text-input', methods=['POST'])
def text_input():
    """Process user text input with basic handling"""
    data = request.get_json()
    user_text = data.get('text', '')
    return jsonify({'user_text': user_text})

@text_bp.route('/analyze-text', methods=['POST'])
def analyze_text_route():
    """
    Comprehensive text analysis with NLP
    Returns grammar, vocabulary, sentiment, readability analysis
    """
    data = request.get_json()
    text = data.get('text', '')
    language = data.get('language', 'english')
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    # Get comprehensive NLP analysis
    result = analyze_text(text, language)
    
    return jsonify(result)

@text_bp.route('/check-grammar', methods=['POST'])
def check_grammar_route():
    """
    Advanced grammar checking with detailed explanations
    """
    data = request.get_json()
    text = data.get('text', '')
    language = data.get('language', 'english')
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    result = check_grammar(text, language)
    
    return jsonify(result)

@text_bp.route('/extract-vocabulary', methods=['POST'])
def extract_vocabulary_route():
    """
    Extract and analyze vocabulary from text
    Returns key words, phrases, idioms with definitions
    """
    data = request.get_json()
    text = data.get('text', '')
    language = data.get('language', 'english')
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    result = extract_vocabulary(text, language)
    
    return jsonify(result)

@text_bp.route('/detect-level', methods=['POST'])
def detect_level_route():
    """
    Detect language proficiency level from text
    Returns CEFR level (A1-C2) and detailed assessment
    """
    data = request.get_json()
    text = data.get('text', '')
    language = data.get('language', 'english')
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    result = detect_level(text, language)
    
    return jsonify(result)

@text_bp.route('/analyze-sentiment', methods=['POST'])
def analyze_sentiment_route():
    """
    Analyze sentiment and emotions in text
    """
    data = request.get_json()
    text = data.get('text', '')
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    result = analyze_sentiment(text)
    
    return jsonify(result)

@text_bp.route('/generate-exercises', methods=['POST'])
def generate_exercises_route():
    """
    Generate personalized exercises based on input text
    Returns grammar, vocabulary, writing, and speaking exercises
    """
    data = request.get_json()
    text = data.get('text', '')
    language = data.get('language', 'english')
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    result = generate_exercises(text, language)
    
    return jsonify(result)

@text_bp.route('/compare-texts', methods=['POST'])
def compare_texts_route():
    """
    Compare student text with reference text
    Useful for checking answers and improvements
    """
    data = request.get_json()
    student_text = data.get('student_text', '')
    reference_text = data.get('reference_text', '')
    language = data.get('language', 'english')
    
    if not student_text or not reference_text:
        return jsonify({'success': False, 'error': 'Both texts required'}), 400
    
    result = compare_texts(student_text, reference_text, language)
    
    return jsonify(result)

@text_bp.route('/detect-intent', methods=['POST'])
def detect_intent_route():
    """
    Detect user's intent and extract entities
    Useful for chatbot and conversation understanding
    """
    data = request.get_json()
    text = data.get('text', '')
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    result = detect_intent(text)
    
    return jsonify(result)

@text_bp.route('/personalized-feedback', methods=['POST'])
def personalized_feedback_route():
    """
    Generate personalized feedback based on learning context
    """
    data = request.get_json()
    text = data.get('text', '')
    language = data.get('language', 'english')
    context = data.get('context', {
        'level': 'beginner',
        'previous_errors': [],
        'goals': []
    })
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    result = get_personalized_feedback(text, context, language)
    
    return jsonify(result)

@text_bp.route('/process-text-complete', methods=['POST'])
def process_text_complete():
    """
    Complete text processing with NLP and AI tutor
    Combines Gemini AI with NLP analysis for comprehensive feedback
    """
    data = request.get_json()
    text = data.get('text', '')
    language = data.get('language', 'english')
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    # Get Gemini AI processing
    ai_result = process_text(text)
    
    # Get NLP analysis
    nlp_analysis = analyze_text(text, language)
    
    # Get grammar check
    grammar_check = check_grammar(text, language)
    
    # Get vocabulary analysis
    vocabulary = extract_vocabulary(text, language)
    
    # Combine all results
    combined_result = {
        'success': True,
        'ai_tutor_response': ai_result,
        'nlp_analysis': nlp_analysis.get('analysis', {}),
        'grammar_details': grammar_check.get('grammar_check', {}),
        'vocabulary_insights': vocabulary.get('vocabulary', {})
    }
    
    return jsonify(combined_result)

