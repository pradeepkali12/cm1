from flask import Blueprint, request, jsonify, session
from database import create_user, verify_user, update_user_language, get_user_progress

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/signup', methods=['POST'])
def signup():
    """User signup endpoint"""
    data = request.get_json()
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    
    if not all([username, email, password]):
        return jsonify({'success': False, 'error': 'All fields required'}), 400
    
    result = create_user(username, email, password)
    
    if result['success']:
        session['user_id'] = result['user_id']
        session['username'] = username
        return jsonify(result), 201
    else:
        return jsonify(result), 400

@auth_bp.route('/login', methods=['POST'])
def login():
    """User login endpoint"""
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    if not all([username, password]):
        return jsonify({'success': False, 'error': 'Username and password required'}), 400
    
    result = verify_user(username, password)
    
    if result['success']:
        user = result['user']
        session['user_id'] = user['id']
        session['username'] = user['username']
        session['selected_language'] = user['selected_language']
        session['current_level'] = user['current_level']
        return jsonify(result), 200
    else:
        return jsonify(result), 401

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """User logout endpoint"""
    session.clear()
    return jsonify({'success': True, 'message': 'Logged out successfully'})

@auth_bp.route('/set-language', methods=['POST'])
def set_language():
    """Set user's learning language"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    data = request.get_json()
    language = data.get('language')
    
    if language not in ['english', 'hindi', 'tamil']:
        return jsonify({'success': False, 'error': 'Invalid language'}), 400
    
    update_user_language(session['user_id'], language)
    session['selected_language'] = language
    session['current_level'] = 'letter'
    
    return jsonify({'success': True, 'language': language})

@auth_bp.route('/progress', methods=['GET'])
def progress():
    """Get user's learning progress"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    language = request.args.get('language')
    progress_data = get_user_progress(session['user_id'], language)
    
    return jsonify({'success': True, 'progress': progress_data})

@auth_bp.route('/current-user', methods=['GET'])
def current_user():
    """Get current logged-in user info"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not logged in'}), 401
    
    return jsonify({
        'success': True,
        'user': {
            'id': session['user_id'],
            'username': session['username'],
            'selected_language': session.get('selected_language', 'english'),
            'current_level': session.get('current_level', 'letter')
        }
    })
