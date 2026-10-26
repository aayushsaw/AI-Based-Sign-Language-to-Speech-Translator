# AI-Based Sign Language to Speech Translator

Real-time Indian Sign Language (ISL) recognition and text-to-speech translation system supporting both **static letter/number gestures** and **dynamic word sequences**.

## Features
- **Static Gesture Recognition**: Hand landmark extraction with MediaPipe + PyTorch MLP classifier (`letter/`, `backend_api_letter.py`).
- **Dynamic Word Recognition**: Sequence-based LSTM model with data augmentation (`word/`, `newbackend.py`).
- **Text-to-Speech Output**: Cached audio synthesis via `pyttsx3` and browser speech integration.
- **Web Interface**: React + TypeScript + Vite + Tailwind CSS (`frontend3/`).

## Quick Start

### Backend
```bash
pip install -r requirements.txt
python newbackend.py
```

### Frontend
```bash
cd frontend3
npm install
npm run dev
```

## Environment Configuration
Copy `frontend3/.env.example` to `frontend3/.env` and set `VITE_API_URL` to your running Flask backend URL (default: `http://localhost:5000`).
