AI Voice assistant

structure:-
Mic>>STT >>Ollama >> TTS >> UI

UI={
mic button,
transcript box,
response box,

    running locally by ollama

}

# Offline Voice Assistant (Ollama)

A fully offline voice-based AI assistant built using local speech-to-text, on-device LLMs via Ollama, and offline text-to-speech.

## Features

- Local speech-to-text (Whisper)
- On-device LLM inference using Ollama
- Offline text-to-speech
- Streamlit-based UI
- No external APIs or internet usage

## Tech Stack

- Python
- Streamlit
- Ollama
- faster-whisper
- pyttsx3 / system TTS

## Why Offline?

- Privacy-first
- Zero API cost
- Runs entirely on local hardware
