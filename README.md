<p align="center"><img src="docs/img/banner.png" alt="Gesturity: fist, swipe right, open palm, swipe left, thumbs up"></p>

<p align="center"><b>A password you perform instead of type.</b><br>
Show your webcam the right hand poses and swipes, in the right order, and the screen unlocks.</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-1f9d4d?labelColor=101513" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/python-3.12%2B-1f9d4d?labelColor=101513&logo=python&logoColor=f2f6f3" alt="Python 3.12+">
  <img src="https://img.shields.io/badge/vision-MediaPipe_%2B_OpenCV-1f9d4d?labelColor=101513&logo=opencv&logoColor=f2f6f3" alt="Vision: MediaPipe and OpenCV">
  <img src="https://img.shields.io/badge/status-work_in_progress-d62f2f?labelColor=101513" alt="Status: work in progress">
</p>

![A hand performs the five steps and the demo screen changes from LOCKED to UNLOCKED](docs/img/demo.gif)

<sub>The real app, fed with simulated video made from MediaPipe's sample photos.</sub>

> [!WARNING]
> **This is a fun project and it is not finished.** It opens a demo window and never touches your real login. Do not use it as security.

## Why

For fun. The plan is to unlock a virtual machine with it first, then my own computer: Omarchy, other Linux or Windows. Because why not.

## Try it

You need a webcam, Git and [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
uvx --python 3.12 --from git+https://github.com/Sairanyx/Gesturity gesturity
```

The first run downloads the hand model (about 8 MB). Then do this with one hand, and pause briefly after each step:

**fist → swipe right → open palm → swipe left → thumbs up**

- Keep the same pose while you swipe.
- The screen shows no progress on purpose, but the terminal does.
- Stuck? The demo PIN is `1234`. Press <kbd>Esc</kbd> to quit.
- Wrong camera? Add `--camera 1`.

Video is processed on your computer and is never saved.

## How it works

![Webcam to MediaPipe hand points, then pose and swipe detection, then the sequence check, then unlocked](docs/img/how-it-works.png)

1. **Find the hand.** [MediaPipe](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker) finds 21 points on the hand in every frame.
2. **Read the pose.** Simple rules check which fingers are extended. The points are first scaled to the palm, so distance from the camera does not matter.
3. **Ignore the flicker.** The last 5 frames vote, and the pose must hold for 0.4 seconds.
4. **Read the swipe.** A swipe is a quick palm movement left, right, up or down. The hand must slow down before the next one counts.
5. **Check the order.** A small state machine follows the sequence:

![From locked through four steps to unlocked. A wrong step goes back to locked](docs/img/sequence.png)

A move from the sequence at the wrong time starts you over. Moves that are not in the sequence are ignored.

### The poses it knows

![Hand points for fist, peace, open palm and thumbs up](docs/img/poses.png)

To change the sequence, edit `SEQUENCE` in [`lock_screen.py`](src/gesture_unlock/lock_screen.py). Use these four poses and `SWIPE_LEFT`, `SWIPE_RIGHT`, `SWIPE_UP` or `SWIPE_DOWN`.

## What is left to do

**Works now**
- [x] Four poses and four swipe directions
- [x] Sequences that mix poses and swipes
- [x] Demo lock screen with a PIN fallback and an unlock sound

**Next**
- [ ] Choose your own sequence, PIN and sound in a settings window
- [ ] Start over if a step takes too long
- [ ] Tell thumbs up from thumbs down
- [ ] A better looking lock screen and a quieter terminal

**Later**
- [ ] Two hands at once
- [ ] Record your own gestures, such as a shape drawn in the air
- [ ] Unlock a real login, in a virtual machine first
- [ ] Then Omarchy and other Linux (through PAM) and Windows (through a credential provider)

**Before it can protect anything real**
- [ ] Store the sequence and PIN safely. They are plain text in the code today
- [ ] Limit wrong attempts
- [ ] Deal with people watching. Anyone who sees the sequence can copy it, because it does not check whose hand it is

## Development

```bash
git clone https://github.com/Sairanyx/Gesturity && cd Gesturity
uv run gesturity                   # the demo lock screen
uv run scripts/check_gestures.py   # live view of poses, fingers and swipes
uv run pytest
```

| File in [`src/gesture_unlock/`](src/gesture_unlock) | What it does |
|---|---|
| `lock_screen.py` | The demo window |
| `pipeline.py` | Connects all the steps for each frame |
| `normalisation.py`, `static.py` | Hand points to pose |
| `stability.py` | Vote and hold time |
| `movement.py` | Swipes |
| `sequence.py` | The state machine |
| `actions.py` | What happens on unlock, such as the sound |
| `assets.py` | Finds the sound and downloads the hand model |

[`scripts/`](scripts) has small tools to check the camera, the hand points and the gestures.

## License

[MIT](LICENSE)

---

Part of my portfolio. More projects and my studies: [journey-to-ai-robotics](https://github.com/Sairanyx/journey-to-ai-robotics)
