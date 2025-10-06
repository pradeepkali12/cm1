"""
NLP Routes - Advanced Natural Language Processing endpoints
Provides specialized NLP features for language learning
"""

from flask import Blueprint, request, jsonify, session
from services.nlp_service import (
    nlp_service,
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
from services.chat_service import analyze_conversation_quality
from database import get_db_connection
import json
from datetime import datetime

nlp_bp = Blueprint('nlp', __name__)

@nlp_bp.route('/full-analysis', methods=['POST'])
def full_nlp_analysis():
    """
    Complete NLP analysis pipeline
    Returns all available NLP insights
    """
    data = request.get_json()
    text = data.get('text', '')
    language = data.get('language', 'english')
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    try:
        # Run all analyses
        comprehensive = analyze_text(text, language)
        grammar = check_grammar(text, language)
        vocabulary = extract_vocabulary(text, language)
        level = detect_level(text, language)
        sentiment = analyze_sentiment(text)
        exercises = generate_exercises(text, language)
        
        return jsonify({
            'success': True,
            'comprehensive_analysis': comprehensive.get('analysis', {}),
            'grammar_details': grammar.get('grammar_check', {}),
            'vocabulary_insights': vocabulary.get('vocabulary', {}),
            'proficiency_level': level.get('level_assessment', {}),
            'sentiment_analysis': sentiment.get('sentiment', {}),
            'practice_exercises': exercises.get('exercises', {})
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@nlp_bp.route('/quick-check', methods=['POST'])
def quick_check():
    """
    Quick text check for grammar and basic issues
    Fast response for real-time feedback
    """
    data = request.get_json()
    text = data.get('text', '')
    language = data.get('language', 'english')
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    result = check_grammar(text, language)
    
    if result['success']:
        grammar_check = result['grammar_check']
        return jsonify({
            'success': True,
            'is_correct': grammar_check.get('is_correct', False),
            'score': grammar_check.get('overall_score', 0),
            'quick_feedback': grammar_check.get('corrected_text', text),
            'error_count': len(grammar_check.get('errors', []))
        })
    
    return jsonify(result), 500

@nlp_bp.route('/vocabulary-builder', methods=['POST'])
def vocabulary_builder():
    """
    Extract vocabulary and create learning cards
    """
    data = request.get_json()
    text = data.get('text', '')
    language = data.get('language', 'english')
    user_level = data.get('user_level', 'beginner')
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    result = extract_vocabulary(text, language)
    
    if result['success']:
        vocabulary = result['vocabulary']
        key_words = vocabulary.get('key_vocabulary', [])
        
        # Filter by difficulty if user level provided
        if user_level:
            filtered_words = [
                word for word in key_words 
                if word.get('difficulty', '').lower() in [user_level.lower(), 'beginner']
                or user_level.lower() == 'advanced'
            ]
        else:
            filtered_words = key_words
        
        # Create learning cards
        learning_cards = []
        for word_info in filtered_words[:10]:  # Limit to 10 words
            card = {
                'word': word_info.get('word', ''),
                'definition': word_info.get('definition', ''),
                'example': word_info.get('example_sentence', ''),
                'part_of_speech': word_info.get('part_of_speech', ''),
                'difficulty': word_info.get('difficulty', ''),
                'synonyms': word_info.get('synonyms', [])
            }
            learning_cards.append(card)
        
        return jsonify({
            'success': True,
            'learning_cards': learning_cards,
            'phrases': vocabulary.get('phrases', []),
            'total_vocabulary': len(key_words)
        })
    
    return jsonify(result), 500

@nlp_bp.route('/proficiency-test', methods=['POST'])
def proficiency_test():
    """
    Comprehensive proficiency assessment
    Can analyze multiple texts for better accuracy
    """
    data = request.get_json()
    texts = data.get('texts', [])  # Array of text samples
    language = data.get('language', 'english')
    
    if not texts or not isinstance(texts, list):
        return jsonify({'success': False, 'error': 'Provide array of text samples'}), 400
    
    # Combine texts for analysis
    combined_text = " ".join(texts)
    
    result = detect_level(combined_text, language)
    
    if result['success']:
        assessment = result['level_assessment']
        
        # Add sample count to assessment
        assessment['samples_analyzed'] = len(texts)
        assessment['total_words'] = len(combined_text.split())
        
        return jsonify({
            'success': True,
            'proficiency_assessment': assessment
        })
    
    return jsonify(result), 500

@nlp_bp.route('/writing-coach', methods=['POST'])
def writing_coach():
    """
    Comprehensive writing feedback and improvement suggestions
    """
    data = request.get_json()
    text = data.get('text', '')
    language = data.get('language', 'english')
    writing_goal = data.get('goal', 'general')  # essay, email, story, etc.
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    # Get multiple analyses
    grammar_result = check_grammar(text, language)
    analysis_result = analyze_text(text, language)
    vocab_result = extract_vocabulary(text, language)
    
    if grammar_result['success'] and analysis_result['success']:
        feedback = {
            'grammar_feedback': grammar_result['grammar_check'],
            'overall_analysis': analysis_result['analysis'],
            'vocabulary_insights': vocab_result.get('vocabulary', {}),
            'writing_tips': [
                f"Your text has {len(text.split())} words and {len(text.split('.'))} sentences.",
                f"Grammar score: {grammar_result['grammar_check'].get('overall_score', 0)}/100",
                f"Vocabulary richness: {analysis_result['analysis'].get('vocabulary_analysis', {}).get('vocabulary_richness', 0)}/100"
            ],
            'improvement_areas': []
        }
        
        # Add specific improvement suggestions
        if grammar_result['grammar_check'].get('errors'):
            feedback['improvement_areas'].append({
                'area': 'Grammar',
                'priority': 'high',
                'suggestion': 'Focus on the grammar errors highlighted above'
            })
        
        if analysis_result['analysis'].get('vocabulary_analysis', {}).get('vocabulary_richness', 0) < 50:
            feedback['improvement_areas'].append({
                'area': 'Vocabulary',
                'priority': 'medium',
                'suggestion': 'Try using more varied vocabulary and synonyms'
            })
        
        return jsonify({
            'success': True,
            'writing_feedback': feedback
        })
    
    return jsonify({'success': False, 'error': 'Analysis failed'}), 500

@nlp_bp.route('/conversation-analysis', methods=['POST'])
def conversation_analysis():
    """
    Analyze a conversation for learning insights
    """
    data = request.get_json()
    conversation_history = data.get('conversation', [])
    language = data.get('language', 'english')
    
    if not conversation_history:
        return jsonify({'success': False, 'error': 'No conversation provided'}), 400
    
    result = analyze_conversation_quality(conversation_history, language)
    
    return jsonify(result)

@nlp_bp.route('/personalized-learning-plan', methods=['POST'])
def personalized_learning_plan():
    """
    Generate a personalized learning plan based on NLP analysis
    """
    data = request.get_json()
    sample_texts = data.get('sample_texts', [])
    language = data.get('language', 'english')
    learning_goals = data.get('goals', [])
    
    if not sample_texts:
        return jsonify({'success': False, 'error': 'Provide sample texts'}), 400
    
    # Analyze proficiency
    combined_text = " ".join(sample_texts)
    level_result = detect_level(combined_text, language)
    analysis_result = analyze_text(combined_text, language)
    
    if level_result['success'] and analysis_result['success']:
        level_info = level_result['level_assessment']
        analysis_info = analysis_result['analysis']
        
        learning_plan = {
            'current_level': level_info.get('proficiency_level', 'Unknown'),
            'strengths': level_info.get('strengths', []),
            'weaknesses': level_info.get('weaknesses', []),
            'recommended_focus': [],
            'study_plan': {
                'grammar': {
                    'priority': 'high' if analysis_info.get('grammar_analysis', {}).get('grammar_score', 100) < 70 else 'medium',
                    'topics': level_info.get('next_steps', [])
                },
                'vocabulary': {
                    'priority': 'high' if analysis_info.get('vocabulary_analysis', {}).get('vocabulary_richness', 100) < 60 else 'medium',
                    'focus': 'Expand vocabulary range and use more complex words'
                },
                'practice': {
                    'reading': 'Daily reading at your level',
                    'writing': 'Journal writing for 10-15 minutes daily',
                    'speaking': 'Practice conversations with AI tutor',
                    'listening': 'Listen to native content'
                }
            },
            'milestones': [
                {'level': level_info.get('recommended_level', 'B1'), 'timeframe': '2-3 months'},
                {'level': 'Next level up', 'timeframe': '6 months'}
            ]
        }
        
        return jsonify({
            'success': True,
            'learning_plan': learning_plan
        })
    
    return jsonify({'success': False, 'error': 'Analysis failed'}), 500

@nlp_bp.route('/save-analysis', methods=['POST'])
def save_analysis():
    """
    Save NLP analysis results to database for tracking progress
    """
    data = request.get_json()
    user_id = session.get('user_id') or data.get('user_id', 'anonymous')
    text = data.get('text', '')
    language = data.get('language', 'english')
    analysis_type = data.get('type', 'general')
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    try:
        # Run analysis
        result = analyze_text(text, language)
        level_result = detect_level(text, language)
        
        if result['success']:
            # Save to database
            conn = get_db_connection()
            cursor = conn.cursor()
            
            analysis_data = {
                'comprehensive': result.get('analysis', {}),
                'level': level_result.get('level_assessment', {})
            }
            
            cursor.execute('''
                INSERT INTO nlp_analysis (user_id, text, language, analysis_type, analysis_data, timestamp)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (user_id, text, language, analysis_type, json.dumps(analysis_data), datetime.now().isoformat()))
            
            conn.commit()
            analysis_id = cursor.lastrowid
            conn.close()
            
            return jsonify({
                'success': True,
                'analysis_id': analysis_id,
                'message': 'Analysis saved successfully'
            })
        
        return jsonify(result), 500
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@nlp_bp.route('/progress-tracking', methods=['GET'])
def progress_tracking():
    """
    Track user's language learning progress over time using NLP data
    """
    user_id = session.get('user_id') or request.args.get('user_id', 'anonymous')
    language = request.args.get('language', 'english')
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT timestamp, analysis_data
            FROM nlp_analysis
            WHERE user_id = ? AND language = ?
            ORDER BY timestamp DESC
            LIMIT 20
        ''', (user_id, language))
        
        rows = cursor.fetchall()
        conn.close()
        
        if not rows:
            return jsonify({
                'success': True,
                'message': 'No analysis history found',
                'progress': []
            })
        
        progress_data = []
        for row in rows:
            timestamp, data_json = row
            data = json.loads(data_json)
            progress_data.append({
                'timestamp': timestamp,
                'level': data.get('level', {}).get('proficiency_level', 'Unknown'),
                'grammar_score': data.get('comprehensive', {}).get('grammar_analysis', {}).get('grammar_score', 0),
                'vocabulary_score': data.get('comprehensive', {}).get('vocabulary_analysis', {}).get('vocabulary_richness', 0)
            })
        
        return jsonify({
            'success': True,
            'progress': progress_data,
            'total_analyses': len(progress_data)
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500
