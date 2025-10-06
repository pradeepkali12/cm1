"""
NLP Service - Comprehensive Natural Language Processing for Language Learning
Provides advanced text analysis, grammar checking, sentiment analysis, and more
"""

import re
import json
from collections import Counter
from typing import Dict, List, Tuple, Any
import google.generativeai as genai
from config import GEMINI_API_KEY

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

class NLPService:
    """Comprehensive NLP service for language learning"""
    
    def __init__(self):
        self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
    
    def analyze_text_comprehensive(self, text: str, language: str = 'english') -> Dict[str, Any]:
        """
        Comprehensive text analysis including grammar, vocabulary, sentiment, and complexity
        
        Args:
            text: Input text to analyze
            language: Language of the text
        
        Returns:
            Dictionary with comprehensive analysis
        """
        try:
            prompt = f"""You are an advanced NLP system analyzing text for language learning purposes.

Text: "{text}"
Language: {language}

Provide comprehensive analysis in JSON format:
{{
  "grammar_analysis": {{
    "is_correct": true/false,
    "errors": ["list of grammar errors"],
    "corrections": ["suggested corrections"],
    "grammar_score": 0-100
  }},
  "vocabulary_analysis": {{
    "difficulty_level": "beginner/intermediate/advanced",
    "complex_words": ["list of complex words"],
    "word_count": number,
    "unique_words": number,
    "vocabulary_richness": 0-100
  }},
  "sentiment_analysis": {{
    "sentiment": "positive/negative/neutral",
    "confidence": 0-100,
    "emotion": "happy/sad/angry/neutral/excited/etc"
  }},
  "readability": {{
    "complexity_score": 0-100,
    "reading_level": "elementary/middle/high/college",
    "sentence_structure": "simple/complex/compound"
  }},
  "language_features": {{
    "tense_usage": ["present/past/future"],
    "voice": "active/passive",
    "formality": "formal/informal/neutral"
  }},
  "suggestions": ["improvement suggestions"],
  "overall_score": 0-100
}}
"""
            
            response = self.model.generate_content(prompt)
            result = self._extract_json(response.text)
            
            # Add basic metrics
            result['text_metrics'] = self._calculate_text_metrics(text)
            
            return {
                "success": True,
                "analysis": result
            }
            
        except Exception as e:
            print(f"Error in comprehensive analysis: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
    
    def check_grammar_advanced(self, text: str, language: str = 'english') -> Dict[str, Any]:
        """
        Advanced grammar checking with detailed explanations
        
        Args:
            text: Text to check
            language: Language of the text
        
        Returns:
            Detailed grammar analysis
        """
        try:
            prompt = f"""You are an expert grammar checker for {language} language learners.

Text: "{text}"

Provide detailed grammar analysis in JSON:
{{
  "is_correct": true/false,
  "overall_score": 0-100,
  "errors": [
    {{
      "type": "subject-verb agreement/tense/article/preposition/etc",
      "original": "incorrect phrase",
      "correction": "corrected phrase",
      "explanation": "why it's wrong and how to fix",
      "severity": "low/medium/high"
    }}
  ],
  "corrected_text": "fully corrected version",
  "grammar_rules": ["list of relevant grammar rules"],
  "practice_suggestions": ["suggestions for practice"]
}}
"""
            
            response = self.model.generate_content(prompt)
            result = self._extract_json(response.text)
            
            return {
                "success": True,
                "grammar_check": result
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def extract_vocabulary(self, text: str, language: str = 'english') -> Dict[str, Any]:
        """
        Extract and analyze vocabulary from text
        
        Args:
            text: Input text
            language: Language of text
        
        Returns:
            Vocabulary analysis with definitions and usage
        """
        try:
            prompt = f"""Extract and analyze vocabulary from this {language} text for language learners.

Text: "{text}"

Provide JSON:
{{
  "key_vocabulary": [
    {{
      "word": "word",
      "part_of_speech": "noun/verb/adjective/etc",
      "difficulty": "beginner/intermediate/advanced",
      "definition": "simple definition",
      "example_sentence": "example usage",
      "synonyms": ["similar words"],
      "frequency": "common/uncommon/rare"
    }}
  ],
  "phrases": [
    {{
      "phrase": "phrase",
      "meaning": "meaning",
      "usage_context": "when to use"
    }}
  ],
  "idioms": ["any idioms found"],
  "learning_priority": ["words to focus on learning"]
}}
"""
            
            response = self.model.generate_content(prompt)
            result = self._extract_json(response.text)
            
            return {
                "success": True,
                "vocabulary": result
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def detect_language_level(self, text: str, language: str = 'english') -> Dict[str, Any]:
        """
        Detect the proficiency level of the text
        
        Args:
            text: Input text
            language: Language to analyze
        
        Returns:
            Proficiency level assessment
        """
        try:
            prompt = f"""Analyze the {language} proficiency level demonstrated in this text.

Text: "{text}"

Provide JSON:
{{
  "proficiency_level": "A1/A2/B1/B2/C1/C2 (CEFR)",
  "level_name": "Beginner/Elementary/Intermediate/Upper-Intermediate/Advanced/Proficient",
  "confidence": 0-100,
  "strengths": ["what the learner does well"],
  "weaknesses": ["areas needing improvement"],
  "recommended_level": "suggested study level",
  "assessment": {{
    "grammar_level": "A1-C2",
    "vocabulary_level": "A1-C2",
    "fluency_level": "A1-C2",
    "complexity_level": "A1-C2"
  }},
  "next_steps": ["specific learning recommendations"]
}}
"""
            
            response = self.model.generate_content(prompt)
            result = self._extract_json(response.text)
            
            return {
                "success": True,
                "level_assessment": result
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def analyze_sentiment(self, text: str) -> Dict[str, Any]:
        """
        Analyze sentiment and emotions in text
        
        Args:
            text: Input text
        
        Returns:
            Sentiment analysis
        """
        try:
            prompt = f"""Analyze the sentiment and emotional tone of this text.

Text: "{text}"

Provide JSON:
{{
  "sentiment": "positive/negative/neutral",
  "sentiment_score": -1 to 1 (negative to positive),
  "confidence": 0-100,
  "emotions": [
    {{
      "emotion": "emotion name",
      "intensity": 0-100
    }}
  ],
  "tone": "formal/informal/casual/professional/friendly/etc",
  "mood_indicators": ["words/phrases indicating mood"],
  "emotional_keywords": ["emotionally charged words"]
}}
"""
            
            response = self.model.generate_content(prompt)
            result = self._extract_json(response.text)
            
            return {
                "success": True,
                "sentiment": result
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def generate_exercises(self, text: str, language: str = 'english') -> Dict[str, Any]:
        """
        Generate personalized exercises based on text analysis
        
        Args:
            text: Input text to base exercises on
            language: Target language
        
        Returns:
            Customized exercises
        """
        try:
            prompt = f"""Based on this {language} text, generate personalized learning exercises.

Text: "{text}"

Create JSON with exercises:
{{
  "grammar_exercises": [
    {{
      "type": "fill-in-blank/multiple-choice/correction",
      "question": "question text",
      "options": ["option1", "option2", "option3", "option4"],
      "correct_answer": "correct option",
      "explanation": "why this is correct"
    }}
  ],
  "vocabulary_exercises": [
    {{
      "word": "target word",
      "exercise_type": "definition/usage/synonym",
      "question": "question",
      "answer": "correct answer",
      "hints": ["helpful hints"]
    }}
  ],
  "writing_prompts": [
    {{
      "prompt": "writing exercise prompt",
      "focus": "grammar/vocabulary/structure focus",
      "difficulty": "easy/medium/hard",
      "expected_length": "1-2 sentences/paragraph/etc"
    }}
  ],
  "speaking_prompts": ["conversation starter prompts"]
}}
"""
            
            response = self.model.generate_content(prompt)
            result = self._extract_json(response.text)
            
            return {
                "success": True,
                "exercises": result
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def compare_texts(self, text1: str, text2: str, language: str = 'english') -> Dict[str, Any]:
        """
        Compare two texts for similarity and improvements
        
        Args:
            text1: First text (e.g., student's answer)
            text2: Second text (e.g., model answer)
            language: Language
        
        Returns:
            Comparison analysis
        """
        try:
            prompt = f"""Compare these two {language} texts and analyze differences.

Text 1 (Student): "{text1}"
Text 2 (Reference): "{text2}"

Provide JSON:
{{
  "similarity_score": 0-100,
  "meaning_preserved": true/false,
  "differences": {{
    "grammar_differences": ["list of grammar differences"],
    "vocabulary_differences": ["vocabulary choices"],
    "structure_differences": ["sentence structure differences"]
  }},
  "improvements": ["what's better in text2"],
  "regressions": ["what's worse in text1 if any"],
  "overall_assessment": "detailed comparison",
  "learning_points": ["key takeaways for learner"]
}}
"""
            
            response = self.model.generate_content(prompt)
            result = self._extract_json(response.text)
            
            return {
                "success": True,
                "comparison": result
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def detect_intent(self, text: str) -> Dict[str, Any]:
        """
        Detect the user's intent and context
        
        Args:
            text: User input
        
        Returns:
            Intent analysis
        """
        try:
            prompt = f"""Analyze the intent and context of this message.

Text: "{text}"

Provide JSON:
{{
  "primary_intent": "question/statement/request/greeting/etc",
  "intent_confidence": 0-100,
  "entities": [
    {{
      "entity": "detected entity",
      "type": "person/place/time/topic/etc",
      "relevance": "high/medium/low"
    }}
  ],
  "topics": ["main topics"],
  "requires_response": true/false,
  "suggested_response_type": "answer/acknowledgment/question/etc",
  "conversation_context": "casual/educational/formal/etc"
}}
"""
            
            response = self.model.generate_content(prompt)
            result = self._extract_json(response.text)
            
            return {
                "success": True,
                "intent": result
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def generate_personalized_feedback(self, user_text: str, context: Dict[str, Any], language: str = 'english') -> Dict[str, Any]:
        """
        Generate personalized feedback based on user's learning history and context
        
        Args:
            user_text: User's input text
            context: Learning context (level, previous errors, goals)
            language: Target language
        
        Returns:
            Personalized feedback
        """
        try:
            user_level = context.get('level', 'beginner')
            previous_errors = context.get('previous_errors', [])
            learning_goals = context.get('goals', [])
            
            prompt = f"""Generate personalized feedback for a {user_level} {language} learner.

Current text: "{user_text}"
Previous common errors: {previous_errors}
Learning goals: {learning_goals}

Provide JSON:
{{
  "personalized_feedback": "tailored feedback message",
  "progress_assessment": "how they're progressing",
  "error_patterns": ["recurring error patterns noticed"],
  "achievements": ["things they're doing well"],
  "focus_areas": ["specific areas to focus on"],
  "encouragement": "motivational message",
  "next_milestone": "next learning milestone",
  "recommended_practice": [
    {{
      "activity": "activity description",
      "reason": "why this will help",
      "difficulty": "easy/medium/hard"
    }}
  ]
}}
"""
            
            response = self.model.generate_content(prompt)
            result = self._extract_json(response.text)
            
            return {
                "success": True,
                "feedback": result
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def _extract_json(self, text: str) -> Dict[str, Any]:
        """Extract JSON from response text"""
        try:
            # Remove markdown code blocks if present
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0].strip()
            elif "```" in text:
                text = text.split("```")[1].split("```")[0].strip()
            
            return json.loads(text)
        except:
            # Fallback: try to find JSON in text
            import re
            json_match = re.search(r'\{.*\}', text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            raise ValueError("Could not extract JSON from response")
    
    def _calculate_text_metrics(self, text: str) -> Dict[str, Any]:
        """Calculate basic text metrics"""
        words = text.split()
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        return {
            "character_count": len(text),
            "word_count": len(words),
            "sentence_count": len(sentences),
            "avg_word_length": sum(len(w) for w in words) / len(words) if words else 0,
            "avg_sentence_length": len(words) / len(sentences) if sentences else 0,
            "unique_word_ratio": len(set(words)) / len(words) if words else 0
        }

# Global instance
nlp_service = NLPService()

# Convenience functions
def analyze_text(text: str, language: str = 'english') -> Dict[str, Any]:
    """Comprehensive text analysis"""
    return nlp_service.analyze_text_comprehensive(text, language)

def check_grammar(text: str, language: str = 'english') -> Dict[str, Any]:
    """Grammar checking"""
    return nlp_service.check_grammar_advanced(text, language)

def extract_vocabulary(text: str, language: str = 'english') -> Dict[str, Any]:
    """Vocabulary extraction"""
    return nlp_service.extract_vocabulary(text, language)

def detect_level(text: str, language: str = 'english') -> Dict[str, Any]:
    """Language level detection"""
    return nlp_service.detect_language_level(text, language)

def analyze_sentiment(text: str) -> Dict[str, Any]:
    """Sentiment analysis"""
    return nlp_service.analyze_sentiment(text)

def generate_exercises(text: str, language: str = 'english') -> Dict[str, Any]:
    """Generate exercises"""
    return nlp_service.generate_exercises(text, language)

def compare_texts(text1: str, text2: str, language: str = 'english') -> Dict[str, Any]:
    """Compare two texts"""
    return nlp_service.compare_texts(text1, text2, language)

def detect_intent(text: str) -> Dict[str, Any]:
    """Detect intent"""
    return nlp_service.detect_intent(text)

def get_personalized_feedback(user_text: str, context: Dict[str, Any], language: str = 'english') -> Dict[str, Any]:
    """Personalized feedback"""
    return nlp_service.generate_personalized_feedback(user_text, context, language)
