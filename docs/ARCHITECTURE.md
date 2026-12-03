# System Architecture

## 1. Static Letter & Number Pipeline (`letter/`)
- **Landmark Extraction**: MediaPipe Hands extracts 21 2D keypoints per hand (42 features/hand, 84 total for left + right).
- **Classifier**: PyTorch MLP trained with standardized features (`models/landmark_model/final_model.pt` and `scaler_and_map.joblib`).
- **Serving**: `backend_api_letter.py` exposes single-frame inference, top-K alternatives, and `/align` streaming collapse.

## 2. Dynamic Word Pipeline (`word/`)
- **Sequence Capture**: `1_recorder_clips_assisted.py` and `1_recorder_long_take.py` record word clips, converted to `.npz` keypoint sequences (`2_batch_extract_npz.py`, `4_convert_npz_to_sequences.py`).
- **Training**: `5_train_word_lstm.py` and `5_train_word_lstm_aug.py` train temporal LSTM classifiers (`models/word_lstm/`, `models/word_lstm_aug/`).
- **Unified Backend**: `newbackend.py` runs a background sequence worker that processes the latest queued job and supports mode switching via `/set_mode`.

## 3. Repository Layout
- `letter/` — Static alphabet & number dataset tools, training, and evaluation
- `word/` — Dynamic word recording, `.npz` sequence prep, and LSTM training/inference
- `models/` — Saved PyTorch checkpoints and scalers
- `frontend3/` — Latest React + Vite + shadcn/ui web application
- `scripts/` — Environment and setup verification utilities
