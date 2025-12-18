# Transcribe Audio for Free

Goal: A free solution for transcribing Zoom audio recordings and generating summaries for each session, with only 5 minutes of attention needed

## What's Inside

`dnd_transcribe.py` -- SIMPLE AND RELIABLE
- I have the most confidence in this, despite it not having bells and whistles.
- See Setup below to get started.
- Just update the input_audio file path and go; produces a txt transcript that usually works fine if fed into a GPT and given proper character names and instructions. 
- Warning: big files take a long time! (3-hour audio takes ~2 hours)

`dnd_transcribe-summarize.py`
- This adds on an effort to also summarize, but the quality of the LLM I can use while keeping things free is just not good enough IMO for good summary outputs.
- This has its own README with setup.

`m4atotxt`
- This version adds a few features, but I'm not as confident in it.
- Trying to get a time estimate / progress tracker on the transcription process. Not working well yet.

`transcribe_zoom.py`
- This one tries to clean up the transcript and chunk it.

`m4atowav.py` 
- This is kind of a relic, OpenAI's Whisper needed it (so it's still here but not used).


## Setup

You'll need a lot of the same dependencies for all of these, so this section will just focus on setup for `dnd_transcribe.py` since it's the most stable to use.

These scripts use faster‑whisper and a project‑local Python virtual environment. Dependencies are isolated per project and can be cleanly recreated later.


### macOS

**Prerequisites (one‑time)**

Requires Homebrew, Python 3.12, and FFmpeg:

```bash
brew install python@3.12 ffmpeg
```

**Project setup**

From the root of the repository:

```bash
python3.12 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

**Quick check:**

```bash
python -c "from faster_whisper import WhisperModel; print('faster_whisper ok')"
```

### Windows

**Prerequisites (one‑time)**

1. Install Python 3.12 from https://www.python.org/downloads/
- Ensure “Add Python to PATH” is checked during install

2. Install FFmpeg (one of the following):
- With winget:
```
winget install Gyan.FFmpeg
```
- Or install manually and add FFmpeg to your PATH

**Project setup**

From the repository root (PowerShell):

```bash
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

**Quick check:**

```bash
python -c "from faster_whisper import WhisperModel; print('faster_whisper ok')"
```

If activation is blocked, run PowerShell as Administrator once and set:

```bash
Set-ExecutionPolicy RemoteSigned
```

### Linux

**Prerequisites (one‑time)**

Install Python 3.12, venv support, and FFmpeg.

Ubuntu / Debian:
```
sudo apt update
sudo apt install -y python3.12 python3.12-venv ffmpeg
```

Fedora:
```
sudo dnf install -y python3.12 python3.12-devel ffmpeg
```

**Project setup**

From the repository root:

```bash
python3.12 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

**Quick check:**

```bash
python -c "from faster_whisper import WhisperModel; print('faster_whisper ok')"
```


## Working notes:
To do:
⁃ Test if “small” Whisper model is considerably better than “Tiny” or not
⁃ Automate the fiddly bits of grabbing the files and filenames and putting them in the right folders
⁃ Make it all into 1 process ? > trying with `dnd_transcribe-summarize.py`; not satisfied with output quality.

Maybe?
⁃ Create a bot that posts these summaries automatically?
⁃ Make this into a program that runs without all my manual file fiddling?
⁃ Make this into a program that anyone could use, without tech knowledge?


## Prompt sample for summary:

You are an AI assistant tasked with summarizing a full-length D&D session. The transcript provided may contain AI-converted text, so it is not perfect. Your role is to produce a comprehensive, engaging recap of the session that covers all important plot points, character interactions, key battles, discoveries, and pivotal moments while filtering out filler conversation, inside jokes, and fluff that do not contribute to the main storyline.

Be aware that we discussed the previous session at the beginning of the transcript, so you will need to ignore that part.

This session takes place in a fantasy world with made-up names, creatures, and places, so you should handle unique names with consistency, ensuring that any repeated character or location is unified throughout the summary. Be mindful of correcting any inconsistencies or unclear references from the transcript.

Here's how to proceed:

Group information by scene, scenario, or main event taking place, with subpoints underneath to give further detail of what happened. 
Clarify the storyline, highlighting major plot developments and character roles.
Maintain consistency with character names, titles, and locations, making corrections where needed.
Summarize combat sequences by mentioning who participated, notable tactics used, and the outcomes.
Include significant character interactions that drive the narrative or reveal motivations.
Use concise, engaging language that would help players recall the main points and prepare for the next session.
Keep this summary under 2000 characters total, so it can all fit within one Discord post.

Here is the transcript:
