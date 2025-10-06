let currentQuestion = 0;
let questions = [];
let userAnswers = [];
let mediaRecorder;
let audioChunks = [];
let isRecording = false;
let selectedLanguage = 'english';
let levelType = 'letter';

async function loadAssessment() {
    // Get user info
    const userResponse = await fetch('/auth/current-user');
    const userData = await userResponse.json();
    
    if (!userData.success) {
        window.location.href = '/';
        return;
    }

    selectedLanguage = userData.user.selected_language;
    levelType = userData.user.current_level;

    document.getElementById('level-type').textContent = levelType.charAt(0).toUpperCase() + levelType.slice(1) + ' Level';

    // Load questions
    const response = await fetch('/learning/assessment', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            language: selectedLanguage,
            level_type: levelType
        })
    });

    const data = await response.json();
    
    if (data.success) {
        questions = data.questions;
        document.getElementById('total-questions').textContent = questions.length;
        displayQuestion();
    }
}

function displayQuestion() {
    if (currentQuestion >= questions.length) {
        completeAssessment();
        return;
    }

    const question = questions[currentQuestion];
    document.getElementById('question-text').textContent = question.text;
    document.getElementById('expected-answer').textContent = question.expected;
    document.getElementById('current-question').textContent = currentQuestion + 1;
    
    const progress = ((currentQuestion + 1) / questions.length) * 100;
    document.getElementById('progress-fill').style.width = progress + '%';

    // Hide feedback
    document.getElementById('feedback-card').classList.remove('show');
    document.getElementById('text-answer').value = '';
}

async function toggleRecording() {
    const micBtn = document.getElementById('mic-btn');
    
    if (!isRecording) {
        try {
            const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
            mediaRecorder = new MediaRecorder(stream);
            
            mediaRecorder.ondataavailable = (event) => {
                audioChunks.push(event.data);
            };
            
            mediaRecorder.onstop = async () => {
                const audioBlob = new Blob(audioChunks, { type: 'audio/wav' });
                audioChunks = [];
                
                await processAudioAnswer(audioBlob);
                stream.getTracks().forEach(track => track.stop());
            };
            
            mediaRecorder.start();
            isRecording = true;
            micBtn.textContent = '⏹️ Stop Recording';
            micBtn.style.background = '#dc3545';
            
        } catch (error) {
            alert('Microphone access denied. Please allow microphone access or use text input.');
            console.error('Error accessing microphone:', error);
        }
    } else {
        mediaRecorder.stop();
        isRecording = false;
        micBtn.textContent = '🎙️ Speak Now';
        micBtn.style.background = '#667eea';
    }
}

async function processAudioAnswer(audioBlob) {
    // First transcribe audio
    const formData = new FormData();
    formData.append('audio', audioBlob, 'recording.wav');
    
    const transcribeResponse = await fetch('/speech-input', {
        method: 'POST',
        body: formData
    });
    
    const transcribeData = await transcribeResponse.json();
    
    if (transcribeData.transcribed_text) {
        await evaluateAnswer(transcribeData.transcribed_text);
    }
}

async function submitTextAnswer() {
    const userAnswer = document.getElementById('text-answer').value.trim();
    
    if (!userAnswer) {
        alert('Please enter your answer');
        return;
    }
    
    await evaluateAnswer(userAnswer);
}

async function evaluateAnswer(userAnswer) {
    const question = questions[currentQuestion];
    
    const response = await fetch('/learning/evaluate-response', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            user_answer: userAnswer,
            expected_answer: question.expected,
            language: selectedLanguage,
            level_type: levelType,
            question_id: currentQuestion
        })
    });

    const data = await response.json();
    
    if (data.success) {
        const result = data.result;
        userAnswers.push(result);
        displayFeedback(result, userAnswer);
    }
}

function displayFeedback(result, userAnswer) {
    const feedbackCard = document.getElementById('feedback-card');
    const scoreDisplay = document.getElementById('score-display');
    const feedbackText = document.getElementById('feedback-text');
    const correctionText = document.getElementById('correction-text');

    // Display score with color
    const score = result.score || 0;
    scoreDisplay.textContent = `Score: ${score.toFixed(1)}/10`;
    
    if (score >= 8) {
        scoreDisplay.className = 'score-display score-good';
    } else if (score >= 5) {
        scoreDisplay.className = 'score-display score-ok';
    } else {
        scoreDisplay.className = 'score-display score-bad';
    }

    // Display feedback
    feedbackText.innerHTML = `
        <p><strong>Your answer:</strong> ${userAnswer}</p>
        <p><strong>Feedback:</strong> ${result.feedback || 'Good effort!'}</p>
    `;

    // Display correction if available
    if (result.corrected_sentence) {
        correctionText.innerHTML = `
            <p><strong>Correct version:</strong> ${result.corrected_sentence}</p>
        `;
    } else if (result.suggestions) {
        correctionText.innerHTML = `
            <p><strong>Tip:</strong> ${result.suggestions}</p>
        `;
    }

    feedbackCard.classList.add('show');
}

function nextQuestion() {
    currentQuestion++;
    displayQuestion();
}

async function completeAssessment() {
    // Calculate final score and accuracy
    const totalScore = userAnswers.reduce((sum, answer) => sum + (answer.score || 0), 0);
    const avgScore = totalScore / userAnswers.length;
    
    const correctAnswers = userAnswers.filter(a => a.is_correct || a.score >= 7).length;
    const accuracy = (correctAnswers / userAnswers.length) * 100;

    // Save progress
    await fetch('/learning/complete-level', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            language: selectedLanguage,
            level_type: levelType,
            score: avgScore,
            accuracy: accuracy
        })
    });

    // Show completion message
    document.querySelector('.question-card').style.display = 'none';
    document.getElementById('feedback-card').style.display = 'none';
    
    const completeCard = document.getElementById('assessment-complete');
    const finalScore = document.getElementById('final-score');
    const finalFeedback = document.getElementById('final-feedback');

    finalScore.textContent = `${accuracy.toFixed(1)}%`;
    
    if (accuracy >= 80) {
        finalScore.className = 'score-display score-good';
        finalFeedback.innerHTML = `
            <h3>🎉 Congratulations!</h3>
            <p>You passed this level with ${accuracy.toFixed(1)}% accuracy!</p>
            <p>Next level unlocked! Keep up the great work!</p>
        `;
    } else {
        finalScore.className = 'score-display score-ok';
        finalFeedback.innerHTML = `
            <h3>💪 Keep Practicing!</h3>
            <p>You achieved ${accuracy.toFixed(1)}% accuracy.</p>
            <p>You need 80% to unlock the next level. Don't give up!</p>
        `;
    }

    completeCard.classList.add('show');
}

// Load assessment when page loads
loadAssessment();
