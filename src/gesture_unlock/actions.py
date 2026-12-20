"""Here actions are triggered when a gesture sequence completes, of course more subclasses could be added
The Recognition code will fire a general action and each action decides what to do. This method will
keep the what happend separate from the what to do about it"""

import os
import shutil
import subprocess
import sys
from abc import ABC, abstractmethod

# Command line players to try when not on Windows: PipeWire, PulseAudio, ALSA, macOS
PLAYERS = ("pw-play", "paplay", "aplay", "afplay")


def _beep() -> None:
    """A short beep on Windows and the terminal bell everywhere else"""
    if sys.platform == "win32":
        import winsound
        winsound.Beep(880, 200)  # 880 Hz for 200 ms
    else:
        print("\a", end="", flush=True)


def _play_wav(path: str) -> bool:
    """Starts playing a WAV file without waiting for it. Returns False if nothing can play it"""
    if sys.platform == "win32":
        import winsound
        winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC)
        return True
    for player in PLAYERS:
        if shutil.which(player):
            subprocess.Popen([player, path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True
    return False


class Action(ABC):

    """The shared shape is that every action has a run() method included"""

    @abstractmethod
    def run(self) -> None:
        """Idea is that this does the action and the subclasses must implement this"""
        raise NotImplementedError

class PrintAction(Action):
    """Just a print one here for testing  or future messages on sequence reading"""
    def __init__(self, message: str = "Gesture accepted"):
        self._message = message

    def run(self) -> None:
        print(self._message)

class SoundAction(Action):
    """Here is the system sound on completed successful sequence, you can pick your own cool one of course
    theres a folder Sound to do that for and next class under does that"""

    def run(self) -> None:
        _beep()

class WavAction(Action):
    """This makes it so you can add your own custom sound on unlock, it has to be WAV file, 
    if you add none, then it will be the default beep from above"""

    def __init__(self, wav_path: str):
        self._wav_path = wav_path

    def run(self) -> None:
        if not os.path.exists(self._wav_path) or not _play_wav(self._wav_path):
            _beep()
