const micBtn = document.getElementById('mic-btn');
const sendBtn = document.getElementById('send-btn');
const textInput = document.getElementById('text-input');
const conversation = document.getElementById('conversation');
const feedback = document.getElementById('feedback');

let mediaRecorder;
let audioChunks = [];
let isRecording = false;

// Handle microphone recording
micBtn.onclick = async () => {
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
                
                // Send audio to backend
                const formData = new FormData();
                formData.append('audio', audioBlob, 'recording.wav');
                
                feedback.innerText = 'Processing speech...';
                
                try {
                    const response = await fetch('/speech-input', {
                        method: 'POST',
                        body: formData
                    });
                    
                    const data = await response.json();
                    
                    if (data.transcribed_text) {
                        // Process the transcribed text
                        processUserText(data.transcribed_text);
                    } else {
                        feedback.innerText = 'Error transcribing audio';
                    }
                } catch (error) {
                    feedback.innerText = 'Error: ' + error.message;
                }
                
                // Stop all tracks
                stream.getTracks().forEach(track => track.stop());
            };
            
            mediaRecorder.start();
            isRecording = true;
            micBtn.innerText = '⏹️ Stop';
            micBtn.style.background = '#dc3545';
            feedback.innerText = 'Recording...';
            
        } catch (error) {
            feedback.innerText = 'Microphone access denied';
            console.error('Error accessing microphone:', error);
        }
    } else {
        mediaRecorder.stop();
        isRecording = false;
        micBtn.innerText = '🎙️ Speak';
        micBtn.style.background = '#007bff';
    }
};

// Handle text input
sendBtn.onclick = () => {
    const text = textInput.value.trim();
    if (text) {
        processUserText(text);
        textInput.value = '';
    }
};

// Allow Enter key to send message
textInput.onkeypress = (e) => {
    if (e.key === 'Enter') {
        sendBtn.click();
    }
};

// Process user text and get AI response
async function processUserText(text) {
    feedback.innerText = 'Thinking...';
    
    try {
        const response = await fetch('/generate-response', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ user_text: text })
        });
        
        const data = await response.json();
        
        // Display conversation
        conversation.innerHTML += `
            <div class="message user-message">
                <strong>You:</strong> ${data.user_text}
            </div>
        `;
        
        if (data.corrected_text !== data.user_text) {
            conversation.innerHTML += `
                <div class="correction">
                    ✏️ <strong>Correction:</strong> ${data.corrected_text}
                </div>
            `;
        }
        
        conversation.innerHTML += `
            <div class="message tutor-message">
                <strong>Tutor:</strong> ${data.tutor_reply}
            </div>
        `;
        
        // Display feedback
        feedback.innerHTML = `<strong>Feedback:</strong> ${data.feedback}`;
        
        // Play audio if available
        if (data.audio_url) {
            const audio = new Audio(data.audio_url);
            audio.play();
        }
        
        // Scroll to bottom
        conversation.scrollTop = conversation.scrollHeight;
        
    } catch (error) {
        feedback.innerText = 'Error: ' + error.message;
        console.error('Error processing text:', error);
    }
}
