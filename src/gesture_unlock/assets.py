"""Finds the unlock sound and the hand model, so the app runs from any folder"""

import urllib.request
from pathlib import Path

MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/hand_landmarker/"
    "hand_landmarker/float16/latest/hand_landmarker.task"
)
MODEL_FILE = Path.home() / ".cache" / "gesturity" / "hand_landmarker.task"
UNLOCK_SOUND = str(Path(__file__).parent / "sounds" / "unlock.wav")


def model_path() -> str:
    """Returns the path of the hand model and downloads it the first time"""
    if not MODEL_FILE.exists():
        print("Downloading the hand model...")
        MODEL_FILE.parent.mkdir(parents=True, exist_ok=True)
        # Renamed only when complete, so a broken download is never used
        partial = MODEL_FILE.with_suffix(".part")
        urllib.request.urlretrieve(MODEL_URL, partial)
        partial.replace(MODEL_FILE)
    return str(MODEL_FILE)
