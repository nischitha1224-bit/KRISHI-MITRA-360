/**
 * KRISHI MITRA 360° - Multilingual Voice Assistant Engine
 * Supports Kannada (kn-IN), English (en-IN), and Hindi (hi-IN)
 * Web Speech API (Recognition + Synthesis) with AI NLP Integration
 */

class KrishiVoiceAssistant {
    constructor() {
        this.currentLang = 'kn-IN';
        this.langCode = 'kn'; // 'kn', 'en', 'hi'
        this.isListening = false;
        this.recognition = null;
        this.synthesis = window.speechSynthesis;
        this.initElements();
        this.initSpeechRecognition();
        this.bindEvents();
    }

    initElements() {
        this.micBtn = document.getElementById('kmVoiceMicBtn');
        this.statusText = document.getElementById('kmVoiceStatus');
        this.chatLogs = document.getElementById('kmVoiceChatLogs');
        this.textInput = document.getElementById('kmVoiceTextInput');
        this.sendBtn = document.getElementById('kmVoiceSendBtn');
        this.langSelect = document.getElementById('kmVoiceLangSelect');
        this.audioWaves = document.getElementById('kmAudioWaves');
    }

    initSpeechRecognition() {
        window.SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

        if (window.SpeechRecognition) {
            this.recognition = new window.SpeechRecognition();
            this.recognition.continuous = false;
            this.recognition.interimResults = false;
            this.recognition.lang = this.currentLang;

            this.recognition.onstart = () => {
                this.isListening = true;
                this.updateUIListening(true);
            };

            this.recognition.onresult = (event) => {
                const transcript = event.results[0][0].transcript;
                console.log('Voice recognized:', transcript);
                this.appendUserMessage(transcript);
                this.sendQueryToBackend(transcript);
            };

            this.recognition.onerror = (event) => {
                console.warn('Speech recognition error:', event.error);
                this.updateUIListening(false);
                let msg = 'ಧ್ವನಿ ಗುರುತಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. ದಯವಿಟ್ಟು ಮತ್ತೊಮ್ಮೆ ಮಾತನಾಡಿ ಅಥವಾ ಟೈಪ್ ಮಾಡಿ.';
                if (this.langCode === 'en') msg = 'Could not capture speech. Please speak again or type your query.';
                if (this.langCode === 'hi') msg = 'आवाज पहचानने में समस्या हुई। कृपया पुनः बोलें या लिखकर पूछें।';
                this.updateStatus(msg);
            };

            this.recognition.onend = () => {
                this.isListening = false;
                this.updateUIListening(false);
            };
        } else {
            console.warn('Web Speech Recognition API not supported in this browser. Falling back to text mode.');
            if (this.statusText) {
                this.statusText.textContent = 'Voice input not supported on this browser. You can type queries!';
            }
        }
    }

    bindEvents() {
        if (this.micBtn) {
            this.micBtn.addEventListener('click', () => this.toggleListening());
        }

        if (this.sendBtn && this.textInput) {
            this.sendBtn.addEventListener('click', () => {
                const text = this.textInput.value.trim();
                if (text) {
                    this.appendUserMessage(text);
                    this.sendQueryToBackend(text);
                    this.textInput.value = '';
                }
            });

            this.textInput.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    this.sendBtn.click();
                }
            });
        }

        if (this.langSelect) {
            this.langSelect.addEventListener('change', (e) => {
                this.setLanguage(e.target.value);
            });
        }

        // Voice query chips
        document.querySelectorAll('.km-voice-chip').forEach(chip => {
            chip.addEventListener('click', () => {
                const query = chip.getAttribute('data-query');
                const chipLang = chip.getAttribute('data-lang') || 'kn';
                if (chipLang && this.langSelect) {
                    this.langSelect.value = chipLang;
                    this.setLanguage(chipLang);
                }
                this.appendUserMessage(query);
                this.sendQueryToBackend(query);
            });
        });
    }

    setLanguage(langCode) {
        this.langCode = langCode;
        if (langCode === 'kn') {
            this.currentLang = 'kn-IN';
        } else if (langCode === 'hi') {
            this.currentLang = 'hi-IN';
        } else {
            this.currentLang = 'en-IN';
        }

        if (this.recognition) {
            this.recognition.lang = this.currentLang;
        }

        const greetings = {
            'kn': 'ಕೃಷಿ ಮಿತ್ರ ಕೇಳುತ್ತಿದೆ... ಧ್ವನಿ ಬಟನ್ ಒತ್ತಿ ಮಾತನಾಡಿ.',
            'en': 'Krishi Mitra is ready. Tap mic or ask your farming question.',
            'hi': 'कृषि मित्र तैयार है। माइक दबाकर अपना सवाल पूछें।'
        };
        this.updateStatus(greetings[langCode] || greetings['kn']);
    }

    toggleListening() {
        if (!this.recognition) {
            alert('Your browser does not support voice input. Please type your query in the box below.');
            return;
        }

        if (this.isListening) {
            this.recognition.stop();
        } else {
            try {
                this.recognition.start();
            } catch (e) {
                console.error(e);
            }
        }
    }

    updateUIListening(listening) {
        if (!this.micBtn) return;

        if (listening) {
            this.micBtn.classList.add('km-voice-pulse', 'btn-danger');
            this.micBtn.classList.remove('btn-success');
            if (this.audioWaves) this.audioWaves.style.display = 'flex';
            this.updateStatus(
                this.langCode === 'kn' ? '🎙️ ನಿಮ್ಮ ಪ್ರಶ್ನೆಯನ್ನು ಆಲಿಸುತ್ತಿದ್ದೇನೆ...' :
                (this.langCode === 'hi' ? '🎙️ आपकी बात सुन रहा हूँ...' : '🎙️ Listening to your query...')
            );
        } else {
            this.micBtn.classList.remove('km-voice-pulse', 'btn-danger');
            this.micBtn.classList.add('btn-success');
            if (this.audioWaves) this.audioWaves.style.display = 'none';
        }
    }

    updateStatus(text) {
        if (this.statusText) {
            this.statusText.textContent = text;
        }
    }

    appendUserMessage(text) {
        if (!this.chatLogs) return;
        const msgDiv = document.createElement('div');
        msgDiv.className = 'd-flex justify-content-end mb-3';
        msgDiv.innerHTML = `
            <div class="bg-success text-white p-3 rounded-4 shadow-sm" style="max-width: 80%;">
                <div class="fw-bold small mb-1"><i class="fa-solid fa-user me-1"></i> You</div>
                <div>${text}</div>
            </div>
        `;
        this.chatLogs.appendChild(msgDiv);
        this.chatLogs.scrollTop = this.chatLogs.scrollHeight;
    }

    appendBotMessage(text) {
        if (!this.chatLogs) return;
        const msgDiv = document.createElement('div');
        msgDiv.className = 'd-flex justify-content-start mb-3';
        msgDiv.innerHTML = `
            <div class="bg-white border p-3 rounded-4 shadow-sm" style="max-width: 85%;">
                <div class="fw-bold text-success small mb-1">
                    <i class="fa-solid fa-robot me-1"></i> Krishi Mitra AI (ಕೃಷಿ ಮಿತ್ರ)
                </div>
                <div class="text-dark">${text}</div>
                <button class="btn btn-sm btn-link text-success p-0 mt-2 text-decoration-none speak-again-btn">
                    <i class="fa-solid fa-volume-high me-1"></i> Speak again
                </button>
            </div>
        `;
        msgDiv.querySelector('.speak-again-btn').addEventListener('click', () => {
            this.speakText(text);
        });
        this.chatLogs.appendChild(msgDiv);
        this.chatLogs.scrollTop = this.chatLogs.scrollHeight;
    }

    sendQueryToBackend(query) {
        this.updateStatus('AI ಉತ್ತರವನ್ನು ಸಿದ್ಧಪಡಿಸುತ್ತಿದೆ... / Generating answer...');

        fetch('/api/voice-query', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                query: query,
                language: this.langCode
            })
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                this.appendBotMessage(data.response);
                this.speakText(data.response);
                this.updateStatus('ಉತ್ತರ ನೀಡಲಾಗಿದೆ / Answered.');
            }
        })
        .catch(err => {
            console.error('Error fetching voice query:', err);
            this.appendBotMessage('ಕ್ಷಮಿಸಿ, ಸಂಪರ್ಕ ದೋಷ ಸಂಭವಿಸಿದೆ. Sorry, a network error occurred.');
            this.updateStatus('Error.');
        });
    }

    speakText(text) {
        if (!this.synthesis) return;

        // Cancel any pending speech
        this.synthesis.cancel();

        const utterance = new SpeechSynthesisUtterance(text);
        utterance.lang = this.currentLang;
        utterance.rate = 0.95; // Slightly slower for clear rural comprehension
        utterance.pitch = 1.0;

        // Try to select an Indian locale voice if available
        const voices = this.synthesis.getVoices();
        const matchedVoice = voices.find(v => v.lang.startsWith(this.langCode));
        if (matchedVoice) {
            utterance.voice = matchedVoice;
        }

        utterance.onstart = () => {
            if (this.audioWaves) this.audioWaves.style.display = 'flex';
        };

        utterance.onend = () => {
            if (this.audioWaves) this.audioWaves.style.display = 'none';
        };

        this.synthesis.speak(utterance);
    }
}

document.addEventListener('DOMContentLoaded', () => {
    window.krishiVoice = new KrishiVoiceAssistant();
});
