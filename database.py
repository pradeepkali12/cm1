import sqlite3
import hashlib
from datetime import datetime

DATABASE = 'language_learning.db'

def get_db_connection():
    """Get database connection (alias for compatibility)"""
    return get_db()

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with all required tables"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            selected_language TEXT DEFAULT 'english',
            current_level TEXT DEFAULT 'letter',
            chat_unlocked INTEGER DEFAULT 0,
            consecutive_correct INTEGER DEFAULT 0,
            total_questions_answered INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Progress table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            language TEXT NOT NULL,
            level TEXT NOT NULL,
            score REAL DEFAULT 0,
            accuracy REAL DEFAULT 0,
            completed INTEGER DEFAULT 0,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Learning levels table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS learning_levels (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            language TEXT NOT NULL,
            level_type TEXT NOT NULL,
            level_number INTEGER NOT NULL,
            content TEXT NOT NULL,
            unlock_threshold REAL DEFAULT 80.0
        )
    ''')
    
    # Questions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            language TEXT NOT NULL,
            level_type TEXT NOT NULL,
            level_number INTEGER NOT NULL,
            question_text TEXT NOT NULL,
            expected_answer TEXT NOT NULL,
            difficulty TEXT DEFAULT 'beginner'
        )
    ''')
    
    # User responses table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_responses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            question_id INTEGER NOT NULL,
            language TEXT NOT NULL,
            level_type TEXT NOT NULL,
            user_answer TEXT NOT NULL,
            is_correct INTEGER DEFAULT 0,
            score REAL DEFAULT 0,
            feedback TEXT,
            needs_remediation INTEGER DEFAULT 0,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id),
            FOREIGN KEY (question_id) REFERENCES questions (id)
        )
    ''')
    
    # NLP Analysis table - Store comprehensive text analysis
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS nlp_analysis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            text TEXT NOT NULL,
            language TEXT NOT NULL,
            analysis_type TEXT DEFAULT 'general',
            analysis_data TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # User Vocabulary table - Track learned vocabulary
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_vocabulary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            word TEXT NOT NULL,
            language TEXT NOT NULL,
            definition TEXT,
            part_of_speech TEXT,
            difficulty_level TEXT,
            learned_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            practice_count INTEGER DEFAULT 0,
            mastery_level INTEGER DEFAULT 0,
            last_practiced TIMESTAMP
        )
    ''')
    
    # Learning Analytics table - Track detailed learning patterns
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS learning_analytics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            language TEXT NOT NULL,
            metric_type TEXT NOT NULL,
            metric_value REAL,
            metadata TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Grammar Patterns table - Track recurring grammar errors
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS grammar_patterns (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            language TEXT NOT NULL,
            error_type TEXT NOT NULL,
            error_count INTEGER DEFAULT 1,
            example_text TEXT,
            correction_attempts INTEGER DEFAULT 0,
            last_occurrence TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Personalized Recommendations table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS recommendations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            language TEXT NOT NULL,
            recommendation_type TEXT NOT NULL,
            recommendation_text TEXT NOT NULL,
            priority TEXT DEFAULT 'medium',
            completed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Database initialized successfully!")

def hash_password(password):
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def create_user(username, email, password):
    """Create new user account"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        hashed_pw = hash_password(password)
        
        cursor.execute('''
            INSERT INTO users (username, email, password)
            VALUES (?, ?, ?)
        ''', (username, email, hashed_pw))
        
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        return {"success": True, "user_id": user_id}
    except sqlite3.IntegrityError:
        return {"success": False, "error": "Username or email already exists"}

def verify_user(username, password):
    """Verify user credentials"""
    conn = get_db()
    cursor = conn.cursor()
    hashed_pw = hash_password(password)
    
    cursor.execute('''
        SELECT id, username, email, selected_language, current_level, chat_unlocked, 
               consecutive_correct, total_questions_answered
        FROM users
        WHERE username = ? AND password = ?
    ''', (username, hashed_pw))
    
    user = cursor.fetchone()
    conn.close()
    
    if user:
        return {
            "success": True,
            "user": {
                "id": user[0],
                "username": user[1],
                "email": user[2],
                "selected_language": user[3],
                "current_level": user[4],
                "chat_unlocked": user[5],
                "consecutive_correct": user[6],
                "total_questions_answered": user[7]
            }
        }
    return {"success": False, "error": "Invalid credentials"}

def update_user_language(user_id, language):
    """Update user's selected language"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE users
        SET selected_language = ?, current_level = 'letter'
        WHERE id = ?
    ''', (language, user_id))
    
    conn.commit()
    conn.close()

def update_user_level(user_id, level):
    """Update user's current learning level"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE users
        SET current_level = ?
        WHERE id = ?
    ''', (level, user_id))
    
    conn.commit()
    conn.close()

def save_progress(user_id, language, level, score, accuracy, completed=0):
    """Save user's learning progress"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO progress (user_id, language, level, score, accuracy, completed)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (user_id, language, level, score, accuracy, completed))
    
    conn.commit()
    conn.close()

def get_user_progress(user_id, language=None):
    """Get user's learning progress"""
    conn = get_db()
    cursor = conn.cursor()
    
    if language:
        cursor.execute('''
            SELECT language, level, AVG(score) as avg_score, AVG(accuracy) as avg_accuracy,
                   SUM(completed) as total_completed, MAX(timestamp) as last_activity
            FROM progress
            WHERE user_id = ? AND language = ?
            GROUP BY language, level
            ORDER BY timestamp DESC
        ''', (user_id, language))
    else:
        cursor.execute('''
            SELECT language, level, AVG(score) as avg_score, AVG(accuracy) as avg_accuracy,
                   SUM(completed) as total_completed, MAX(timestamp) as last_activity
            FROM progress
            WHERE user_id = ?
            GROUP BY language, level
            ORDER BY timestamp DESC
        ''', (user_id,))
    
    progress = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in progress]

def save_user_response(user_id, question_id, user_answer, is_correct, score, feedback):
    """Save user's response to a question"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO user_responses (user_id, question_id, user_answer, is_correct, score, feedback)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (user_id, question_id, user_answer, is_correct, score, feedback))
    
    conn.commit()
    conn.close()

def save_user_response_extended(user_id, question_id, language, level_type, user_answer, is_correct, score, feedback, needs_remediation=0):
    """Save user's response with extended information"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO user_responses (user_id, question_id, language, level_type, user_answer, 
                                   is_correct, score, feedback, needs_remediation)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (user_id, question_id, language, level_type, user_answer, is_correct, score, feedback, needs_remediation))
    
    conn.commit()
    conn.close()

def update_user_stats(user_id, is_correct, increment_questions=True):
    """Update user's consecutive correct answers and total questions"""
    conn = get_db()
    cursor = conn.cursor()
    
    if is_correct:
        cursor.execute('''
            UPDATE users
            SET consecutive_correct = consecutive_correct + 1,
                total_questions_answered = total_questions_answered + ?
            WHERE id = ?
        ''', (1 if increment_questions else 0, user_id))
    else:
        cursor.execute('''
            UPDATE users
            SET consecutive_correct = 0,
                total_questions_answered = total_questions_answered + ?
            WHERE id = ?
        ''', (1 if increment_questions else 0, user_id))
    
    conn.commit()
    conn.close()

def unlock_chat_mode(user_id):
    """Unlock chat mode after completing all levels"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE users
        SET chat_unlocked = 1
        WHERE id = ?
    ''', (user_id,))
    
    conn.commit()
    conn.close()

def get_user_stats(user_id):
    """Get detailed user statistics"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT username, selected_language, current_level, chat_unlocked,
               consecutive_correct, total_questions_answered
        FROM users
        WHERE id = ?
    ''', (user_id,))
    
    user = cursor.fetchone()
    
    if not user:
        conn.close()
        return None
    
    # Get response statistics
    cursor.execute('''
        SELECT 
            COUNT(*) as total_responses,
            SUM(is_correct) as correct_responses,
            AVG(score) as avg_score,
            language, level_type
        FROM user_responses
        WHERE user_id = ?
        GROUP BY language, level_type
    ''', (user_id,))
    
    response_stats = cursor.fetchall()
    conn.close()
    
    return {
        "username": user[0],
        "selected_language": user[1],
        "current_level": user[2],
        "chat_unlocked": user[3],
        "consecutive_correct": user[4],
        "total_questions_answered": user[5],
        "level_stats": [dict(row) for row in response_stats]
    }

def get_recent_responses(user_id, limit=10):
    """Get user's recent question responses"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT language, level_type, user_answer, is_correct, score, 
               feedback, needs_remediation, timestamp
        FROM user_responses
        WHERE user_id = ?
        ORDER BY timestamp DESC
        LIMIT ?
    ''', (user_id, limit))
    
    responses = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in responses]

def check_level_completion(user_id, language, level_type):
    """Check if user should advance to next level (3 correct in a row at current level)"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT is_correct
        FROM user_responses
        WHERE user_id = ? AND language = ? AND level_type = ?
        ORDER BY timestamp DESC
        LIMIT 3
    ''', (user_id, language, level_type))
    
    recent = cursor.fetchall()
    conn.close()
    
    if len(recent) >= 3:
        return all(row[0] == 1 for row in recent)
    
    return False

# Initialize database on import
init_db()
