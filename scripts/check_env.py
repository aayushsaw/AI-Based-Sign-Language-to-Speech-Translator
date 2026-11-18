#!/usr/bin/env python3
"""Verify Python dependencies and required model checkpoints before starting the backend."""

from pathlib import Path
import importlib

REQUIRED_PACKAGES = [
    "flask",
    "flask_cors",
    "numpy",
    "cv2",
    "mediapipe",
    "torch",
    "joblib",
    "pyttsx3",
]

REQUIRED_PATHS = [
    Path("models/landmark_model/final_model.pt"),
    Path("models/landmark_model/scaler_and_map.joblib"),
    Path("models/word_lstm/best.pt"),
]


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    missing_pkgs = []
    for pkg in REQUIRED_PACKAGES:
        try:
            importlib.import_module(pkg)
        except Exception:
            missing_pkgs.append(pkg)

    missing_files = [str(p) for p in REQUIRED_PATHS if not (root / p).exists()]

    if missing_pkgs:
        print("Missing Python packages:", ", ".join(missing_pkgs))
    else:
        print("All required Python packages are installed.")

    if missing_files:
        print("Missing model files:", ", ".join(missing_files))
    else:
        print("All required model checkpoints are present.")

    return 1 if (missing_pkgs or missing_files) else 0


if __name__ == "__main__":
    raise SystemExit(main())
