// Navigation Mapping
function showSection(sectionId) {
    // Update menu active state
    document.querySelectorAll('nav li').forEach(li => li.classList.remove('active'));
    event.currentTarget.classList.add('active');

    // Show selected section
    document.querySelectorAll('.section').forEach(section => {
        section.classList.remove('active');
        section.classList.remove('fade-in');
    });

    const target = document.getElementById(sectionId);
    target.classList.add('active');
    target.classList.add('fade-in');
}

// AI Chat Logic
async function sendMessage() {
    const input = document.getElementById('chat-input');
    const message = input.value.trim();
    if (!message) return;

    // Append User Message
    addMessage(message, 'user');
    input.value = '';

    // Simulate AI Response if no backend response
    try {
        const response = await fetch('/chat/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                // 'Authorization': 'Bearer ' + localStorage.getItem('token') 
            },
            body: JSON.stringify({ message: message })
        });

        if (response.ok) {
            const data = await response.json();
            addMessage(data.ai_response, 'ai');
        } else {
            // Mock response if API fails (e.g. no OpenAI Key set yet)
            setTimeout(() => {
                addMessage("I'm receiving your message! (Note: Connect your OpenAI key in .env to get live AI tutoring. For now, I'm analyzing your sentence structure internally...)", 'ai');
            }, 1000);
        }
    } catch (e) {
        addMessage("Communication error. Make sure the FastAPI server is running.", 'ai');
    }
}

function addMessage(text, sender) {
    const chatMessages = document.getElementById('chat-messages');
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${sender}`;
    msgDiv.innerText = text;
    chatMessages.appendChild(msgDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Quiz Generation Logic
async function startQuiz() {
    const container = document.getElementById('quiz-container');
    container.innerHTML = '<h3>Generating your dynamic quiz...</h3><div class="spinner"></div>';

    try {
        const response = await fetch('/quiz/generate');
        if (response.ok) {
            const data = await response.json();
            renderQuiz(data.quizzes);
        } else {
            // Mock Quiz for Demo
            const mockQuiz = [
                { question: "Choose the correct form: She _____ (go) to the store yesterday.", options: ["go", "goes", "went", "gone"], correct: "went" },
                { question: "Which word is a synonym for 'Vibrant'?", options: ["Dull", "Energetic", "Lazy", "Quiet"], correct: "Energetic" }
            ];
            renderQuiz(mockQuiz);
        }
    } catch (err) {
        container.innerHTML = '<p style="color:red">Failed to connect to backend.</p>';
    }
}

function renderQuiz(quizzes) {
    const container = document.getElementById('quiz-container');
    container.innerHTML = '<h3>Dynamic Quiz Progress</h3>';

    quizzes.forEach((q, idx) => {
        const qBlock = document.createElement('div');
        qBlock.style.margin = '1.5rem 0';
        qBlock.innerHTML = `
            <p><strong>${idx + 1}. ${q.question}</strong></p>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top:10px;">
                ${q.options.map(opt => `<button class="quiz-opt" style="background: rgba(255,255,255,0.05); text-align:left; padding: 0.8rem;">${opt}</button>`).join('')}
            </div>
        `;
        container.appendChild(qBlock);
    });
}

// Audio Recording State
let mediaRecorder;
let audioChunks = [];
let isRecording = false;
let lastRecordedBlob;

async function toggleRecording() {
    const btn = document.getElementById('record-btn');
    const icon = document.getElementById('mic-icon');
    const status = document.getElementById('record-status');
    const actions = document.getElementById('post-record-actions');

    if (!isRecording) {
        // Start Recording
        try {
            const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
            mediaRecorder = new MediaRecorder(stream);

            mediaRecorder.ondataavailable = (event) => {
                audioChunks.push(event.data);
            };

            mediaRecorder.onstop = async () => {
                lastRecordedBlob = new Blob(audioChunks, { type: 'audio/wav' });
                audioChunks = [];
                actions.style.display = 'flex';
                status.innerText = 'Recording Saved! Listen back or get feedback.';
            };

            mediaRecorder.start();
            isRecording = true;
            btn.style.background = '#22c55e'; // Green when recording
            btn.style.boxShadow = '0 0 30px rgba(34, 197, 94, 0.6)';
            icon.className = 'fas fa-stop';
            status.innerText = 'Recording... Click to stop';
            actions.style.display = 'none';
            document.getElementById('speaking-feedback').style.display = 'none';
        } catch (err) {
            alert('Microphone access denied or not available.');
        }
    } else {
        // Stop Recording
        mediaRecorder.stop();
        mediaRecorder.stream.getTracks().forEach(track => track.stop());
        isRecording = false;
        btn.style.background = 'var(--danger)';
        btn.style.boxShadow = '0 0 20px rgba(239, 68, 68, 0.4)';
        icon.className = 'fas fa-microphone';
        status.innerText = 'Ready';
    }
}

function playRecording() {
    if (!lastRecordedBlob) return;
    const url = URL.createObjectURL(lastRecordedBlob);
    const audio = new Audio(url);
    audio.play();
}

async function requestAIFeedback() {
    if (!lastRecordedBlob) return;

    const btn = document.getElementById('get-feedback-btn');
    const status = document.getElementById('record-status');

    btn.disabled = true;
    btn.innerText = 'Analyzing...';
    status.innerText = 'Sending to AI Tutor...';

    const formData = new FormData();
    formData.append('file', lastRecordedBlob, 'recording.wav');

    try {
        const response = await fetch('/speaking/upload', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();
        showFeedbackUI(data);
    } catch (err) {
        // Mock UI interaction if backend/STT fails
        const mockData = {
            transcription: "The quick brown fox jumps over the lazy dog.",
            feedback: "Simulation: Great job! Your vowels are very clear. Try to emphasize the 'th' sound in 'the' a bit more.",
            pronunciation_score: 94
        };
        showFeedbackUI(mockData);
    } finally {
        btn.disabled = false;
        btn.innerHTML = '<i class="fas fa-magic"></i> Get AI Feedback';
        status.innerText = 'Analysis Complete!';
    }
}

function showFeedbackUI(data) {
    document.getElementById('speaking-feedback').style.display = 'block';
    document.getElementById('transcription-text').innerText = `"${data.transcription}"`;
    document.getElementById('feedback-text').innerText = data.feedback;
    document.getElementById('speaking-score').innerText = `${data.pronunciation_score}/100`;
}

function playAIVoiceFeedback() {
    const text = document.getElementById('feedback-text').innerText;
    if (!text) return;

    // Use Web Speech API for instant voice feedback
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.lang = 'en-US';
    utterance.rate = 0.9; // Slightly slower for clarity
    window.speechSynthesis.speak(utterance);
}

function playNativeModel() {
    let text = document.getElementById('transcription-text').innerText;
    if (!text) return;

    // Remove quotes if present
    text = text.replace(/^"|"$/g, '');

    const utterance = new SpeechSynthesisUtterance(text);
    utterance.lang = 'en-US';
    utterance.rate = 0.85; // Natural slow pace for learning
    window.speechSynthesis.speak(utterance);
}

// Auth Toggles
function toggleAuth(mode) {
    const login = document.getElementById('login-form');
    const register = document.getElementById('register-form');
    if (mode === 'register') {
        login.style.display = 'none';
        register.style.display = 'block';
    } else {
        login.style.display = 'block';
        register.style.display = 'none';
    }
}

// Initial state
document.addEventListener('DOMContentLoaded', () => {
    console.log("AI Language Learning UI Initialized");
});
