"""Finds the files Gesturity needs, so it runs from any folder"""

import os
import sys
import urllib.request
from pathlib import Path

MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/hand_landmarker/"
    "hand_landmarker/float16/latest/hand_landmarker.task"
)
UNLOCK_SOUND = str(Path(__file__).parent / "sounds" / "unlock.wav")


def cache_dir() -> Path:
    """The per-user folder where the downloaded model is kept"""
    if sys.platform == "win32":
        base = os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local"
    else:
        base = os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache"
    return Path(base) / "gesturity"


def model_path() -> str:
    """Returns the path of the hand model and downloads it the first time (about 8 MB)"""
    path = cache_dir() / "hand_landmarker.task"
    if not path.exists():
        print("Downloading the hand model...")
        path.parent.mkdir(parents=True, exist_ok=True)
        # Renamed only when complete, so a broken download is never used
        partial = path.with_suffix(".part")
        urllib.request.urlretrieve(MODEL_URL, partial)
        partial.replace(path)
    return str(path)
