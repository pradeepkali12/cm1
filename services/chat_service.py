"""
Chat Service - Conversational AI tutor for free-form practice with NLP
Unlocked after completing all learning levels
Enhanced with sentiment analysis, intent detection, and contextual understanding
"""

import google.generativeai as genai
from config import GEMINI_API_KEY
from services.nlp_service import analyze_sentiment, detect_intent, check_grammar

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

def generate_chat_response(user_message, language='english', conversation_history=None, enable_nlp=True):
    """
    Generate conversational response in the target language with NLP enhancements
    
    Args:
        user_message: User's message
        language: Target language (english, hindi, tamil)
        conversation_history: List of previous messages (optional)
        enable_nlp: Enable NLP analysis (default: True)
    
    Returns:
        dict with 'response', 'corrections', 'suggestions', 'nlp_insights'
    """
    try:
        # NLP Analysis of user's message
        nlp_insights = {}
        if enable_nlp:
            # Analyze sentiment
            sentiment_result = analyze_sentiment(user_message)
            if sentiment_result['success']:
                nlp_insights['sentiment'] = sentiment_result['sentiment']
            
            # Detect intent
            intent_result = detect_intent(user_message)
            if intent_result['success']:
                nlp_insights['intent'] = intent_result['intent']
            
            # Check grammar
            grammar_result = check_grammar(user_message, language)
            if grammar_result['success']:
                nlp_insights['grammar'] = grammar_result['grammar_check']
        
        # Get system prompt for language
        system_prompt = CHAT_SYSTEM_PROMPTS.get(language.lower(), CHAT_SYSTEM_PROMPTS['english'])
        
        # Build conversation context with NLP insights
        context = f"{system_prompt}\n\n"
        
        # Add NLP context to help AI respond better
        if nlp_insights:
            sentiment_info = nlp_insights.get('sentiment', {})
            intent_info = nlp_insights.get('intent', {})
            
            if sentiment_info:
                sentiment = sentiment_info.get('sentiment', 'neutral')
                emotion = sentiment_info.get('emotions', [])
                context += f"[User's sentiment: {sentiment}"
                if emotion:
                    context += f", emotions detected: {emotion[0]['emotion'] if emotion else 'none'}"
                context += "]\n"
            
            if intent_info:
                primary_intent = intent_info.get('primary_intent', 'unknown')
                context += f"[User's intent: {primary_intent}]\n"
            
            context += "\n"
        
        if conversation_history:
            for msg in conversation_history[-5:]:  # Last 5 messages for context
                role = msg.get('role', 'user')
                content = msg.get('content', '')
                context += f"{role}: {content}\n"
        
        context += f"user: {user_message}\n\n"
        
        # Add instruction based on NLP insights
        if nlp_insights.get('grammar', {}).get('errors'):
            context += "Note: The user made some grammar errors. Gently correct them in your response.\n"
        
        context += "Provide a natural, contextually appropriate response that helps the learner improve."
        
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
        
        # Extract grammar corrections from NLP
        if nlp_insights.get('grammar', {}).get('errors'):
            for error in nlp_insights['grammar']['errors']:
                corrections.append(f"{error.get('original', '')} → {error.get('correction', '')} ({error.get('explanation', '')})")
        
        # Simple parsing - look for common patterns in AI response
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
            "language": language,
            "nlp_insights": nlp_insights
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

def analyze_conversation_quality(conversation_history, language='english'):
    """
    Analyze the quality of a conversation for learning insights
    
    Args:
        conversation_history: List of conversation messages
        language: Language of conversation
    
    Returns:
        dict with conversation analysis
    """
    try:
        # Extract user messages only
        user_messages = [msg['content'] for msg in conversation_history if msg.get('role') == 'user']
        
        if not user_messages:
            return {
                "success": False,
                "error": "No user messages to analyze"
            }
        
        # Combine messages for analysis
        combined_text = " ".join(user_messages)
        
        # Analyze with NLP
        from services.nlp_service import analyze_text, detect_level
        
        text_analysis = analyze_text(combined_text, language)
        level_assessment = detect_level(combined_text, language)
        
        # Calculate conversation metrics
        metrics = {
            "total_messages": len(user_messages),
            "total_words": sum(len(msg.split()) for msg in user_messages),
            "avg_message_length": sum(len(msg.split()) for msg in user_messages) / len(user_messages),
            "vocabulary_diversity": len(set(combined_text.lower().split())) / len(combined_text.split()) if combined_text else 0
        }
        
        return {
            "success": True,
            "conversation_metrics": metrics,
            "text_analysis": text_analysis.get('analysis', {}),
            "proficiency_assessment": level_assessment.get('level_assessment', {}),
            "overall_quality": "Good" if metrics["vocabulary_diversity"] > 0.6 else "Needs Improvement"
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

