from flask import Flask, render_template, session
from routes.speech_routes import speech_bp
from routes.text_routes import text_bp
from routes.ai_routes import ai_bp
from routes.auth_routes import auth_bp
from routes.learning_routes import learning_bp
from routes.chat_routes import chat_bp
from routes.nlp_routes import nlp_bp
import os

app = Flask(__name__)

# Secret key for session management
app.secret_key = os.urandom(24)

# Register blueprints
app.register_blueprint(speech_bp)
app.register_blueprint(text_bp)
app.register_blueprint(ai_bp)
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(learning_bp, url_prefix='/learning')
app.register_blueprint(chat_bp, url_prefix='/chat')
app.register_blueprint(nlp_bp, url_prefix='/nlp')  # New NLP routes

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/learn')
def learn():
    return render_template('learn.html')

@app.route('/chat')
def chat():
    return render_template('chat.html')

if __name__ == "__main__":
    app.run(debug=True)