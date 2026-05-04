# 🎵 Python Rhythm Game

A lightweight, 2D rhythm game built using Python and Pygame. Players must hit falling notes in time with the music to score points and build combos. This project also includes a beatmap generation tool using `librosa` to automatically detect song beats and create playable levels from any audio file.

## ✨ Features

- **Dynamic Beatmaps:** Reads note positions dynamically from a `.txt` file.
- **Scoring Tiers:** Awards points based on timing accuracy (**PERFECT**, **GREAT**, **OK**, and **MISS**).
- **Combo System:** Tracks consecutive successful hits; resets upon missing a note.
- **Visual Feedback:** Real-time text pop-ups and color-coded feedback for hit accuracy.
- **"Tap Anywhere" Input:** Play using any keyboard key or by tapping/clicking the screen.
- **Custom Auto-Mapper:** Generates `.txt` beatmaps from `.wav` or `.mp3` files using audio onset detection.

## 🛠️ Prerequisites

To run this project, you will need **Python 3.x** installed on your system.

You will also need to install the following Python libraries:

Bash

`pip install pygame librosa`

*(Note: `librosa` is only required for the beatmap generator script, not the main game itself).*

## 📂 Project Structure

For the game to run correctly, your project folder should look something like this:

```plaintext

your-project-folder
│
├── main.py                # The main Pygame script
├── generator.py           # The librosa beatmap generator script
├── 0001.mp3               # Your audio file
├── 0001.beatmap.txt       # The generated beatmap text file
└── README.md              # This documentation file
```

## 🚀 Getting Started

### 1. Generate a Beatmap

If you haven't already, use the `librosa` script to generate a beatmap for your chosen audio file.

1. Open `generator.py` (or whatever you named your onset detection script).
2. Ensure your input audio file path and output text file path match your assets.
3. Run the script:Bash

    `python generator.py`

4. A text file containing timestamps (e.g., `0001.beatmap.txt`) will be generated.

### 2. Play the Game

1. Open the main game script (`main.py`).
2. Ensure the `audio_file` and `beatmap_file` variables point to your generated files.
    `audio_file = './0001.mp3'
    beatmap_file = './0001.beatmap.txt'`

3. Run the game:

    `python main.py`

## 🎮 How to Play

- Watch the blue circles fall from the top of the screen.
- As the circles overlap the **green target line** at the bottom, press **ANY KEY** or **CLICK THE MOUSE**.
- Your timing determines your score:
- **PERFECT (±0.05s):** 300 Points
- **GREAT (±0.10s):** 100 Points
- **OK (±0.15s):** 50 Points
- **MISS:** 0 Points and your combo breaks!
- The game ends automatically a few seconds after the music stops.

## 🔧 Customization (Constants)

You can easily tweak the feel of the game by adjusting the constants at the top of the `main.py` file:

- `FALL_SPEED`: Increase to make the notes drop faster (harder difficulty).
- `HIT_LINE_Y`: Move the target line higher or lower on the screen.
- `PERFECT_WINDOW`, `GREAT_WINDOW`, `OK_WINDOW`: Tighten or loosen the timing required to score points.
