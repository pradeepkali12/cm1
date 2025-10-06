from flask import Blueprint, request, jsonify

text_bp = Blueprint('text', __name__)

@text_bp.route('/text-input', methods=['POST'])
def text_input():
    data = request.get_json()
    user_text = data.get('text', '')
    return jsonify({'user_text': user_text})
