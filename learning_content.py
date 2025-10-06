"""
Learning content database for multi-language platform
Contains letters, words, sentences, and questions for English, Hindi, and Tamil
"""

LEARNING_CONTENT = {
    "english": {
        "letters": {
            "content": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"],
            "phonetics": ["ay", "bee", "see", "dee", "ee", "eff", "jee", "aych", "eye", "jay"]
        },
        "words": {
            "beginner": [
                {"word": "Hello", "meaning": "Greeting", "pronunciation": "heh-loh"},
                {"word": "Thank you", "meaning": "Expression of gratitude", "pronunciation": "thank yoo"},
                {"word": "Good", "meaning": "Positive quality", "pronunciation": "good"},
                {"word": "Yes", "meaning": "Affirmative", "pronunciation": "yes"},
                {"word": "No", "meaning": "Negative", "pronunciation": "noh"},
                {"word": "Please", "meaning": "Polite request", "pronunciation": "pleez"},
                {"word": "Water", "meaning": "Liquid", "pronunciation": "waw-ter"},
                {"word": "Food", "meaning": "Sustenance", "pronunciation": "food"},
                {"word": "Help", "meaning": "Assistance", "pronunciation": "help"},
                {"word": "Friend", "meaning": "Companion", "pronunciation": "frend"}
            ]
        },
        "sentences": {
            "beginner": [
                "Hello, how are you?",
                "I am fine, thank you.",
                "What is your name?",
                "My name is John.",
                "Nice to meet you.",
                "Where are you from?",
                "I am from India.",
                "Can you help me?",
                "Yes, I can help.",
                "Have a nice day!"
            ]
        },
        "questions": [
            {"text": "Say the letter 'A'", "expected": "A", "type": "letter"},
            {"text": "Say the word 'Hello'", "expected": "Hello", "type": "word"},
            {"text": "Say: 'I am learning English'", "expected": "I am learning English", "type": "sentence"},
            {"text": "Say the letter 'E'", "expected": "E", "type": "letter"},
            {"text": "Say the word 'Thank you'", "expected": "Thank you", "type": "word"},
            {"text": "Say: 'How are you today?'", "expected": "How are you today?", "type": "sentence"},
            {"text": "Say the letter 'I'", "expected": "I", "type": "letter"},
            {"text": "Say the word 'Please'", "expected": "Please", "type": "word"},
            {"text": "Say: 'Can you help me?'", "expected": "Can you help me?", "type": "sentence"},
            {"text": "Say: 'Nice to meet you'", "expected": "Nice to meet you", "type": "sentence"}
        ]
    },
    "hindi": {
        "letters": {
            "content": ["अ", "आ", "इ", "ई", "उ", "ऊ", "ए", "ऐ", "ओ", "औ"],
            "phonetics": ["a", "aa", "i", "ee", "u", "oo", "e", "ai", "o", "au"]
        },
        "words": {
            "beginner": [
                {"word": "नमस्ते", "meaning": "Hello", "pronunciation": "Namaste"},
                {"word": "धन्यवाद", "meaning": "Thank you", "pronunciation": "Dhanyavaad"},
                {"word": "हाँ", "meaning": "Yes", "pronunciation": "Haan"},
                {"word": "नहीं", "meaning": "No", "pronunciation": "Nahin"},
                {"word": "कृपया", "meaning": "Please", "pronunciation": "Kripaya"},
                {"word": "पानी", "meaning": "Water", "pronunciation": "Paani"},
                {"word": "खाना", "meaning": "Food", "pronunciation": "Khaana"},
                {"word": "मदद", "meaning": "Help", "pronunciation": "Madad"},
                {"word": "दोस्त", "meaning": "Friend", "pronunciation": "Dost"},
                {"word": "अच्छा", "meaning": "Good", "pronunciation": "Accha"}
            ]
        },
        "sentences": {
            "beginner": [
                "नमस्ते, आप कैसे हैं?",
                "मैं ठीक हूँ, धन्यवाद।",
                "आपका नाम क्या है?",
                "मेरा नाम राज है।",
                "आपसे मिलकर खुशी हुई।",
                "आप कहाँ से हैं?",
                "मैं भारत से हूँ।",
                "क्या आप मदद कर सकते हैं?",
                "हाँ, मैं मदद कर सकता हूँ।",
                "आपका दिन शुभ हो!"
            ]
        },
        "questions": [
            {"text": "Say the letter 'अ'", "expected": "अ", "type": "letter"},
            {"text": "Say 'नमस्ते' (Namaste)", "expected": "नमस्ते", "type": "word"},
            {"text": "Say: 'मैं हिंदी सीख रहा हूँ'", "expected": "मैं हिंदी सीख रहा हूँ", "type": "sentence"},
            {"text": "Say the letter 'आ'", "expected": "आ", "type": "letter"},
            {"text": "Say 'धन्यवाद' (Thank you)", "expected": "धन्यवाद", "type": "word"},
            {"text": "Say: 'आप कैसे हैं?'", "expected": "आप कैसे हैं?", "type": "sentence"},
            {"text": "Say the letter 'इ'", "expected": "इ", "type": "letter"},
            {"text": "Say 'कृपया' (Please)", "expected": "कृपया", "type": "word"},
            {"text": "Say: 'मुझे मदद चाहिए'", "expected": "मुझे मदद चाहिए", "type": "sentence"},
            {"text": "Say: 'आपसे मिलकर खुशी हुई'", "expected": "आपसे मिलकर खुशी हुई", "type": "sentence"}
        ]
    },
    "tamil": {
        "letters": {
            "content": ["அ", "ஆ", "இ", "ஈ", "உ", "ஊ", "எ", "ஏ", "ஐ", "ஒ"],
            "phonetics": ["a", "aa", "i", "ee", "u", "oo", "e", "ae", "ai", "o"]
        },
        "words": {
            "beginner": [
                {"word": "வணக்கம்", "meaning": "Hello", "pronunciation": "Vanakkam"},
                {"word": "நன்றி", "meaning": "Thank you", "pronunciation": "Nandri"},
                {"word": "ஆம்", "meaning": "Yes", "pronunciation": "Aam"},
                {"word": "இல்லை", "meaning": "No", "pronunciation": "Illai"},
                {"word": "தயவுசெய்து", "meaning": "Please", "pronunciation": "Thayavu seithu"},
                {"word": "தண்ணீர்", "meaning": "Water", "pronunciation": "Thanneer"},
                {"word": "உணவு", "meaning": "Food", "pronunciation": "Unavu"},
                {"word": "உதவி", "meaning": "Help", "pronunciation": "Uthavi"},
                {"word": "நண்பன்", "meaning": "Friend", "pronunciation": "Nanban"},
                {"word": "நல்ல", "meaning": "Good", "pronunciation": "Nalla"}
            ]
        },
        "sentences": {
            "beginner": [
                "வணக்கம், எப்படி இருக்கிறீர்கள்?",
                "நான் நன்றாக இருக்கிறேன், நன்றி.",
                "உங்கள் பெயர் என்ன?",
                "என் பெயர் ராஜ்.",
                "உங்களை சந்தித்ததில் மகிழ்ச்சி.",
                "நீங்கள் எங்கிருந்து வருகிறீர்கள்?",
                "நான் இந்தியாவிலிருந்து வருகிறேன்.",
                "நீங்கள் எனக்கு உதவ முடியுமா?",
                "ஆம், நான் உதவ முடியும்.",
                "உங்கள் நாள் இனிதாக இருக்கட்டும்!"
            ]
        },
        "questions": [
            {"text": "Say the letter 'அ'", "expected": "அ", "type": "letter"},
            {"text": "Say 'வணக்கம்' (Vanakkam)", "expected": "வணக்கம்", "type": "word"},
            {"text": "Say: 'நான் தமிழ் கற்று கொண்டிருக்கிறேன்'", "expected": "நான் தமிழ் கற்று கொண்டிருக்கிறேன்", "type": "sentence"},
            {"text": "Say the letter 'ஆ'", "expected": "ஆ", "type": "letter"},
            {"text": "Say 'நன்றி' (Thank you)", "expected": "நன்றி", "type": "word"},
            {"text": "Say: 'எப்படி இருக்கிறீர்கள்?'", "expected": "எப்படி இருக்கிறீர்கள்?", "type": "sentence"},
            {"text": "Say the letter 'இ'", "expected": "இ", "type": "letter"},
            {"text": "Say 'தயவுசெய்து' (Please)", "expected": "தயவுசெய்து", "type": "word"},
            {"text": "Say: 'எனக்கு உதவி தேவை'", "expected": "எனக்கு உதவி தேவை", "type": "sentence"},
            {"text": "Say: 'உங்களை சந்தித்ததில் மகிழ்ச்சி'", "expected": "உங்களை சந்தித்ததில் மகிழ்ச்சி", "type": "sentence"}
        ]
    }
}

def get_learning_content(language, level_type, difficulty="beginner"):
    """Get learning content for specific language and level"""
    if language not in LEARNING_CONTENT:
        return None
    
    content = LEARNING_CONTENT[language]
    
    if level_type == "letter":
        return content.get("letters", {})
    elif level_type == "word":
        return content.get("words", {}).get(difficulty, [])
    elif level_type == "sentence":
        return content.get("sentences", {}).get(difficulty, [])
    elif level_type == "questions":
        return content.get("questions", [])
    
    return None

def get_questions_by_type(language, question_type=None):
    """Get questions for assessment"""
    if language not in LEARNING_CONTENT:
        return []
    
    questions = LEARNING_CONTENT[language].get("questions", [])
    
    if question_type:
        return [q for q in questions if q["type"] == question_type]
    
    return questions
