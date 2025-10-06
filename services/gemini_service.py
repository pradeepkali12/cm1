import google.generativeai as genai
from config import GEMINI_API_KEY
import json

# Configure Gemini API
genai.configure(api_key=GEMINI_API_KEY)

def process_text(user_text):
    """
    Process user text using Gemini 2.5 Flash for grammar correction and feedback
    """
    if not GEMINI_API_KEY:
        return {
            "user_text": user_text,
            "corrected_text": "Error: Gemini API key not configured",
            "feedback": "",
            "tutor_reply": ""
        }
    
    try:
        # Initialize Gemini model
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        # Create prompt for language learning
        prompt = f"""You are a friendly language learning tutor. Analyze the following text from a language learner:

User's text: "{user_text}"

Please provide:
1. Corrected version (if there are errors)
2. Brief feedback on grammar/vocabulary errors
3. A natural, encouraging reply to continue the conversation

Format your response as JSON:
{{
  "corrected_text": "corrected version here",
  "feedback": "brief explanation of errors",
  "tutor_reply": "your conversational response"
}}

If the text is already correct, set corrected_text to the same as the user's text and feedback to "Great job! No errors."
"""
        
        # Generate response
        response = model.generate_content(prompt)
        
        # Parse the response
        response_text = response.text.strip()
        
        # Extract JSON from response (sometimes wrapped in markdown)
        if "```json" in response_text:
            response_text = response_text.split("```json")[1].split("```")[0].strip()
        elif "```" in response_text:
            response_text = response_text.split("```")[1].split("```")[0].strip()
        
        result = json.loads(response_text)
        result["user_text"] = user_text
        
        return result
        
    except Exception as e:
        print(f"Error processing with Gemini: {str(e)}")
        return {
            "user_text": user_text,
            "corrected_text": user_text,
            "feedback": f"Error: {str(e)}",
            "tutor_reply": "I'm having trouble processing that right now. Could you try again?"
        }

def evaluate_pronunciation(user_answer, expected_answer, language="english"):
    """
    Evaluate pronunciation using Gemini
    """
    if not GEMINI_API_KEY:
        return {
            "score": 0,
            "feedback": "Error: Gemini API key not configured",
            "is_correct": False
        }
    
    try:
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        prompt = f"""You are a language pronunciation expert evaluating a learner's response.

Language: {language}
Expected answer: "{expected_answer}"
User's answer: "{user_answer}"

Evaluate how close the user's answer is to the expected answer. Consider:
1. Phonetic similarity
2. Spelling accuracy
3. Context appropriateness

Provide a JSON response:
{{
  "score": 0-10 (number),
  "feedback": "brief helpful feedback",
  "is_correct": true/false,
  "suggestions": "pronunciation tips if needed"
}}

Be encouraging and helpful!
"""
        
        response = model.generate_content(prompt)
        response_text = response.text.strip()
        
        # Extract JSON
        if "```json" in response_text:
            response_text = response_text.split("```json")[1].split("```")[0].strip()
        elif "```" in response_text:
            response_text = response_text.split("```")[1].split("```")[0].strip()
        
        result = json.loads(response_text)
        return result
        
    except Exception as e:
        print(f"Error evaluating pronunciation: {str(e)}")
        return {
            "score": 5,
            "feedback": "Unable to evaluate. Please try again.",
            "is_correct": False,
            "suggestions": ""
        }

def evaluate_grammar(user_sentence, expected_sentence, language="english"):
    """
    Evaluate grammar and sentence structure using Gemini
    """
    if not GEMINI_API_KEY:
        return {
            "score": 0,
            "feedback": "Error: Gemini API key not configured",
            "is_correct": False,
            "corrected_sentence": user_sentence
        }
    
    try:
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        prompt = f"""You are a language grammar expert evaluating a learner's sentence.

Language: {language}
Expected sentence: "{expected_sentence}"
User's sentence: "{user_sentence}"

Evaluate the user's sentence for:
1. Grammar correctness
2. Word order
3. Meaning preservation
4. Overall fluency

Provide a JSON response:
{{
  "score": 0-10 (number),
  "feedback": "detailed feedback on errors",
  "is_correct": true/false,
  "corrected_sentence": "corrected version",
  "grammar_points": ["list of grammar issues"]
}}

Be encouraging and educational!
"""
        
        response = model.generate_content(prompt)
        response_text = response.text.strip()
        
        # Extract JSON
        if "```json" in response_text:
            response_text = response_text.split("```json")[1].split("```")[0].strip()
        elif "```" in response_text:
            response_text = response_text.split("```")[1].split("```")[0].strip()
        
        result = json.loads(response_text)
        return result
        
    except Exception as e:
        print(f"Error evaluating grammar: {str(e)}")
        return {
            "score": 5,
            "feedback": "Unable to evaluate. Please try again.",
            "is_correct": False,
            "corrected_sentence": user_sentence,
            "grammar_points": []
        }
