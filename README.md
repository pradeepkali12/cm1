# 🌍 Language Learning Buddy

A conversational AI language tutor MVP for real-time speech and text interactions. Learn languages naturally through intelligent conversations with instant feedback!

## ✨ Features
- 🎙️ **Real-time Speech Recognition** - Speak naturally and get instant transcription
- 💬 **Text Chat Interface** - Type messages for text-based learning
- ✏️ **Grammar Correction** - Get real-time corrections and explanations
- 🤖 **AI Tutor Responses** - Engaging, contextual replies powered by Gemini
- 🔊 **Text-to-Speech** - Hear correct pronunciations (FREE with gTTS, or premium with Murf.ai)
- 📊 **Instant Feedback** - Learn from your mistakes with detailed explanations
- 🎯 **Dual TTS Options** - Free Google TTS or premium Murf.ai voices

### 🧠 Advanced NLP Features
- 📝 **Comprehensive Text Analysis** - Grammar, vocabulary, sentiment, and readability analysis
- 🎓 **Proficiency Level Detection** - Automatic CEFR level assessment (A1-C2)
- 📚 **Vocabulary Extraction** - Intelligent word and phrase identification with definitions
- 💡 **Sentiment Analysis** - Understand emotional tone and context
- 🎯 **Intent Detection** - Recognize user's purpose and entities in messages
- ✍️ **Writing Coach** - Detailed feedback on grammar, style, and improvements
- 🔄 **Text Comparison** - Compare student answers with reference texts
- 📈 **Progress Tracking** - Monitor language learning improvement over time
- 🎲 **Personalized Exercises** - Auto-generated practice based on your level
- 🗣️ **Conversation Analysis** - Quality assessment of chat interactions
- 🎯 **Personalized Learning Plans** - Custom study recommendations based on NLP insights

## 🛠️ Tech Stack
| Component | Technology |
|-----------|-----------|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Flask (Python) |
| Speech Recognition | Groq Whisper-Large-v3-Turbo |
| Language Model | Google Gemini 2.0 Flash |
| Text-to-Speech | gTTS (Free) / Murf.ai (Premium) |
| NLP Libraries | spaCy, NLTK, TextBlob, LangDetect |
| Database | SQLite |
| AI/ML | Google Generative AI (Gemini) |

## 📋 Prerequisites
- Python 3.8 or higher
- Microphone access (for speech input)
- API Keys:
  - Groq API Key (for Whisper speech recognition) - **Required**
  - Google Gemini API Key (for AI language processing) - **Required**
  - Murf.ai API Key (for premium text-to-speech) - **Optional** (Free gTTS included)

## 🚀 Setup Instructions

### 1. Clone/Navigate to Project
```bash
cd "c:\Users\pradeep praveen\OneDrive\Desktop\Language Learning Buddy\Language-new\app"
```

### 2. Create Virtual Environment (Recommended)
```bash
python -m venv venv
.\venv\Scripts\activate  # On Windows PowerShell
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API Keys
Edit the `.env` file and add your API keys:
```env
GROQ_API_KEY=your_groq_api_key_here
GEMINI_API_KEY=your_gemini_api_key_here

# TTS Configuration (Choose one)
TTS_METHOD=gtts  # Free Google TTS (Default, no API key needed)

# OR use Murf.ai for premium voices
# TTS_METHOD=murf
# MURF_API_KEY=your_murf_api_key_here
```

**Where to get API Keys:**
- **Groq**: https://console.groq.com/keys
- **Gemini**: https://makersuite.google.com/app/apikey
- **Murf.ai** (Optional): https://murf.ai/api

**Note:** The application works out-of-the-box with free Google TTS (gTTS). No Murf.ai key needed!

### 5. Run the Application
```bash
python app.py
```

### 6. Open in Browser
Navigate to: `http://localhost:5000`

## 📁 Project Structure
```
/app
 ├── app.py                      # Flask application entry point
 ├── config.py                   # Configuration & environment variables
 ├── database.py                 # Database operations and schema
 ├── learning_content.py         # Learning content management
 ├── requirements.txt            # Python dependencies
 ├── .env                        # API keys (not in version control)
 ├── .env.example               # Environment template
 ├── .gitignore                 # Git ignore rules
 ├── README.md                  # This file
 ├── language_learning.db       # SQLite database
 │
 ├── routes/                    # API endpoints
 │   ├── speech_routes.py       # Speech input handling
 │   ├── text_routes.py         # Text input & NLP processing
 │   ├── ai_routes.py           # AI response generation
 │   ├── auth_routes.py         # Authentication routes
 │   ├── learning_routes.py     # Learning progression routes
 │   ├── chat_routes.py         # Chat interface routes
 │   └── nlp_routes.py          # Advanced NLP features
 │
 ├── services/                  # External API integrations & core services
 │   ├── whisper_service.py     # Groq Whisper API
 │   ├── gemini_service.py      # Google Gemini API
 │   ├── tts_service.py         # Text-to-Speech service
 │   ├── chat_service.py        # Conversational AI with NLP
 │   └── nlp_service.py         # Comprehensive NLP analysis
 │
 ├── static/                    # Frontend assets
 │   ├── css/
 │   │   └── style.css         # Styling
 │   ├── js/
 │   │   ├── app.js            # Frontend logic
 │   │   └── learning.js       # Learning interface
 │   └── audio/                # Generated audio files
 │
 └── templates/                # HTML templates
     ├── index.html            # Landing page
     ├── dashboard.html        # User dashboard
     ├── learn.html            # Learning interface
     └── chat.html             # Chat interface
```

## 🎯 API Endpoints

### Core Endpoints
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main chat interface |
| `/speech-input` | POST | Upload audio, get transcription |
| `/text-input` | POST | Send text message |
| `/generate-response` | POST | Get AI feedback and response |

### NLP Endpoints
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/nlp/full-analysis` | POST | Complete NLP analysis with all metrics |
| `/nlp/quick-check` | POST | Fast grammar check for real-time feedback |
| `/nlp/vocabulary-builder` | POST | Extract vocabulary and create learning cards |
| `/nlp/proficiency-test` | POST | Comprehensive CEFR level assessment |
| `/nlp/writing-coach` | POST | Detailed writing feedback and improvements |
| `/nlp/conversation-analysis` | POST | Analyze chat conversation quality |
| `/nlp/personalized-learning-plan` | POST | Generate custom study plan |
| `/nlp/save-analysis` | POST | Save analysis results for progress tracking |
| `/nlp/progress-tracking` | GET | Retrieve learning progress over time |

### Text Processing Endpoints
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/analyze-text` | POST | Comprehensive text analysis |
| `/check-grammar` | POST | Advanced grammar checking |
| `/extract-vocabulary` | POST | Vocabulary extraction with definitions |
| `/detect-level` | POST | Language proficiency detection |
| `/analyze-sentiment` | POST | Sentiment and emotion analysis |
| `/generate-exercises` | POST | Generate personalized exercises |
| `/compare-texts` | POST | Compare student and reference texts |
| `/detect-intent` | POST | Intent detection and entity extraction |
| `/personalized-feedback` | POST | Context-aware feedback generation |
| `/process-text-complete` | POST | Combined AI + NLP processing |

## 💡 Usage Guide

### Text Chat
1. Type your message in the input box
2. Press Enter or click "Send"
3. Receive corrections, feedback, and tutor response

### Voice Chat
1. Click the 🎙️ microphone button
2. Speak your message
3. Click ⏹️ to stop recording
4. Get transcription, corrections, and audio response

### NLP Features Usage

#### Quick Grammar Check
```bash
POST /nlp/quick-check
{
  "text": "I am go to school yesterday",
  "language": "english"
}
```

#### Comprehensive Text Analysis
```bash
POST /nlp/full-analysis
{
  "text": "Your text here",
  "language": "english"
}
```

#### Vocabulary Builder
```bash
POST /nlp/vocabulary-builder
{
  "text": "Text with vocabulary to learn",
  "language": "english",
  "user_level": "beginner"
}
```

#### Proficiency Assessment
```bash
POST /nlp/proficiency-test
{
  "texts": ["Sample text 1", "Sample text 2", "Sample text 3"],
  "language": "english"
}
```

#### Writing Coach
```bash
POST /nlp/writing-coach
{
  "text": "Your essay or writing",
  "language": "english",
  "goal": "essay"
}
```

#### Personalized Learning Plan
```bash
POST /nlp/personalized-learning-plan
{
  "sample_texts": ["Text sample 1", "Text sample 2"],
  "language": "english",
  "goals": ["improve grammar", "expand vocabulary"]
}
```

## 🔧 Configuration

### Customizing Murf.ai Voice
Edit `services/tts_service.py`:
```python
payload = {
    "voiceId": "en-US-wayne",  # Change this
    "style": "Conversational",
    # ... other settings
}
```

Available voices: Check Murf.ai documentation for voice IDs

### Adjusting Gemini Model
Edit `services/gemini_service.py`:
```python
model = genai.GenerativeModel('gemini-2.0-flash-exp')
```

## 🐛 Troubleshooting

### Microphone Not Working
- Ensure browser has microphone permissions
- Check if HTTPS is enabled (required for mic access)
- Try a different browser (Chrome/Edge recommended)

### API Errors
- Verify API keys in `.env` file
- Check API rate limits and quotas
- Review console logs for specific error messages

### Audio Not Playing
- Check browser audio permissions
- Ensure Murf.ai API key is valid
- Verify audio files are being generated in `static/audio/`

## 🚀 Future Enhancements
- [ ] User authentication and profiles
- [ ] Conversation history storage
- [ ] Multi-language support
- [ ] Progress tracking and analytics
- [ ] Grammar heatmap visualization
- [ ] Real-time WebSocket communication
- [ ] Mobile responsive design
- [ ] Voice activity detection
- [ ] Vocabulary builder
- [ ] Pronunciation scoring

## 📝 License
MIT License - Feel free to use and modify!

## 🤝 Contributing
Contributions welcome! Please feel free to submit a Pull Request.

## 📧 Support
For issues or questions, please open an issue on the repository.

---

**Built with ❤️ for language learners worldwide**
