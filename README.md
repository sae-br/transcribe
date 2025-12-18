# m4atotxt — Transcribe Voice Recordings to Text with Whisper

A lightweight Python tool to transcribe `.m4a` audio files into clean text files using [faster-whisper](https://github.com/guillaumekln/faster-whisper).

Automatically grabs the most recent `.m4a` in your Downloads folder, transcribes it, and saves the result as a text file, with a helpful progress bar in case it's a long audio file.


## Features

- Transcribes `.m4a` files to plain `.txt` using OpenAI’s Whisper model (via faster-whisper)
- Automatically picks the most recent .m4a file in your Downloads folder (must first configure to your downloads folder)
- Displays a live progress bar during transcription (based on audio duration)
- Runs on CPU by default — no GPU required
- Outputs a .txt file with the transcript and notifies completion


## 🚀 Installation

### 1. Clone or download this repo

```bash
git clone https://github.com/yourusername/m4atotxt.git
cd m4atotxt
```

### 2. Create a virtual environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install the required Python packages

```bash
pip install faster-whisper tqdm
```

### 4. Install ffmpeg (if not already installed)

macOS (Homebrew):
```bash
brew install ffmpeg
```

Ubuntu/Debian:
```bash
sudo apt install ffmpeg
```

### 5. Update the path to your downloads file

Change the file path on line 19 to your own folder of choice.


## Usage

Just drop your .m4a file into your Downloads folder (or wherever the script points), then run the program.

It will:
- Find the newest .m4a file in your folder
- Transcribe it using the Whisper medium model
- Save the text as filename_transcript.txt in the same location
- Notify you upon completion (or if file cannot be found)


## Configuration

By default, the script uses:
- Model: medium
- Device: cpu
- Compute type: float32

You can edit these directly in m4atotxt.py, or extend the script to accept command-line options.


## Why This Exists

I made this for myself to quickly turn the very long Zoom recordings of my online D&D sessions into a transcript I could generate a session summary from. I wanted something free and offline. If it helps you too, awesome.

Find other things I make like this here or on questadon.com.

MIT — use it, remix it, share it.
Credit or a star is always appreciated!