"""
Chat Service - Conversational AI tutor for free-form practice
Unlocked after completing all learning levels
"""

import google.generativeai as genai
from config import GEMINI_API_KEY

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Chat system prompts for each language
CHAT_SYSTEM_PROMPTS = {
    'english': """You are a friendly English language tutor engaging in natural conversation. 
    Help the student practice conversational English by:
    - Responding naturally to their messages
    - Gently correcting grammar mistakes
    - Suggesting better phrases when appropriate
    - Asking follow-up questions to keep the conversation flowing
    - Using vocabulary appropriate for language learners
    Keep responses conversational and encouraging!""",
    
    'hindi': """You are a friendly Hindi language tutor engaging in natural conversation.
    Help the student practice conversational Hindi by:
    - Responding naturally in Hindi (Devanagari script)
    - Gently correcting grammar mistakes
    - Suggesting better phrases when appropriate
    - Asking follow-up questions to keep the conversation flowing
    - Using vocabulary appropriate for language learners
    आप एक मित्रवत हिंदी शिक्षक हैं। प्राकृतिक बातचीत करें और छात्र की मदद करें।""",
    
    'tamil': """You are a friendly Tamil language tutor engaging in natural conversation.
    Help the student practice conversational Tamil by:
    - Responding naturally in Tamil (Tamil script)
    - Gently correcting grammar mistakes
    - Suggesting better phrases when appropriate
    - Asking follow-up questions to keep the conversation flowing
    - Using vocabulary appropriate for language learners
    நீங்கள் ஒரு நட்பான தமிழ் ஆசிரியர். இயற்கையான உரையாடலில் ஈடுபடுங்கள்."""
}

def generate_chat_response(user_message, language='english', conversation_history=None):
    """
    Generate conversational response in the target language
    
    Args:
        user_message: User's message
        language: Target language (english, hindi, tamil)
        conversation_history: List of previous messages (optional)
    
    Returns:
        dict with 'response', 'corrections', 'suggestions'
    """
    try:
        # Get system prompt for language
        system_prompt = CHAT_SYSTEM_PROMPTS.get(language.lower(), CHAT_SYSTEM_PROMPTS['english'])
        
        # Build conversation context
        context = f"{system_prompt}\n\n"
        
        if conversation_history:
            for msg in conversation_history[-5:]:  # Last 5 messages for context
                role = msg.get('role', 'user')
                content = msg.get('content', '')
                context += f"{role}: {content}\n"
        
        context += f"user: {user_message}\n\nProvide a natural response, and if there are any grammar mistakes or better alternatives, include them as well."
        
        # Create model
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        # Generate response
        response = model.generate_content(context)
        
        # Parse response
        response_text = response.text
        
        # Try to extract corrections and suggestions if present
        corrections = []
        suggestions = []
        main_response = response_text
        
        # Simple parsing - look for common patterns
        if "Correction:" in response_text or "Better:" in response_text:
            lines = response_text.split('\n')
            main_lines = []
            
            for line in lines:
                if line.strip().startswith("Correction:"):
                    corrections.append(line.replace("Correction:", "").strip())
                elif line.strip().startswith("Better:") or line.strip().startswith("Suggestion:"):
                    suggestions.append(line.replace("Better:", "").replace("Suggestion:", "").strip())
                else:
                    main_lines.append(line)
            
            main_response = '\n'.join(main_lines).strip()
        
        return {
            "success": True,
            "response": main_response,
            "corrections": corrections,
            "suggestions": suggestions,
            "language": language
        }
        
    except Exception as e:
        print(f"Error generating chat response: {str(e)}")
        return {
            "success": False,
            "error": str(e),
            "response": "Sorry, I'm having trouble responding right now. Please try again!"
        }

def generate_chat_starter(language='english'):
    """
    Generate a conversation starter question in the target language
    
    Args:
        language: Target language
    
    Returns:
        Conversation starter message
    """
    starters = {
        'english': [
            "Hi! How are you today? What would you like to talk about?",
            "Hello! Tell me about your day. What did you do?",
            "Hey there! What are your hobbies? I'd love to hear about them!",
            "Good to see you! Do you have any plans for the weekend?",
            "Welcome! What's something interesting you learned recently?"
        ],
        'hindi': [
            "नमस्ते! आप कैसे हैं? आप किस बारे में बात करना चाहेंगे?",
            "हैलो! मुझे अपने दिन के बारे में बताएं। आपने क्या किया?",
            "आपके शौक क्या हैं? मैं उनके बारे में सुनना चाहूंगा!",
            "आपको देखकर अच्छा लगा! सप्ताहांत के लिए आपकी क्या योजनाएं हैं?",
            "स्वागत है! हाल ही में आपने कुछ दिलचस्प सीखा है?"
        ],
        'tamil': [
            "வணக்கம்! நீங்கள் எப்படி இருக்கிறீர்கள்? எதைப் பற்றி பேச விரும்புகிறீர்கள்?",
            "வணக்கம்! உங்கள் நாளைப் பற்றி சொல்லுங்கள். நீங்கள் என்ன செய்தீர்கள்?",
            "உங்கள் பொழுதுபோக்குகள் என்ன? அவற்றைப் பற்றி கேட்க விரும்புகிறேன்!",
            "உங்களைப் பார்த்ததில் மகிழ்ச்சி! வார இறுதிக்கு உங்கள் திட்டங்கள் என்ன?",
            "வரவேற்கிறோம்! சமீபத்தில் நீங்கள் கற்றுக்கொண்ட சுவாரஸ்யமான ஏதாவது உண்டா?"
        ]
    }
    
    import random
    return random.choice(starters.get(language.lower(), starters['english']))
