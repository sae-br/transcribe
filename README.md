# D&D Session Transcription & Summary Generator (m4a-to-text)

Transcribes D&D session recordings and generates a formatted Discord recap — two copy-paste-ready posts with scene-by-scene bullet points. Runs locally on a Mac, fully free.

## Why This Exists

I made this for my online D&D group because I wanted something totally free that could handle long audio files. I couldn't find anything already made for this use-case (back in Feb 2025), so, with some updates along the way, here it is! If it helps you too, awesome.

Note: I use a Mac (with 16GB memory), and this solution will only run on a Silicon-based Mac. The time estimates are based on my machine.

Find other things I make like this on questadon.com.

MIT — use it, remix it, share it.
Credit or a star is always appreciated!


## What's Inside

`samples/good-output-2posts.png`
- Shows what the final Discord post should look like (I add some custom frontmatter myself each time)

`dnd_transcribe.py`
- Uses **mlx-whisper** with the **large-v3-turbo** model on Apple Silicon GPU.
- ~20 minutes for a 2–3 hour session (was ~2 hours before the mlx-whisper upgrade).
- Produces a plain `.txt` transcript (no voice identification etc). 

`dnd_transcribe-summarize.py`
- Does transcription + summarization in one run (~25+ minutes total).
- Transcription uses mlx-whisper on Apple Silicon GPU.
- Summarization uses the Groq API (free tier) with llama-3.3-70b-versatile.
- Requires a `GROQ_API_KEY` environment variable.

`dnd_summarize.py` 
- Runs summarization only on an existing `_transcript.txt` file.
- Use this when you already have a transcript and just want to re-run or tweak the summary without waiting for transcription again.
- Uses the Groq API (free tier) with llama-3.3-70b-versatile. Requires a `GROQ_API_KEY` environment variable.



## Setup (macOS — Apple Silicon)

This project uses **mlx-whisper** for transcription (Apple Silicon GPU) and the **Groq API** for summarization. mlx-whisper is Apple Silicon only.

**Prerequisites (one-time)**

```bash
brew install python@3.12 ffmpeg
```

**Project setup**

```bash
python3.12 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
pip install mlx-whisper groq
```

**Set up Groq API key (one-time, free):**

1. Sign up at [console.groq.com](https://console.groq.com) and create a free API key
2. Add it to your shell profile (`~/.zshrc` or `~/.zprofile`):
   ```bash
   export GROQ_API_KEY="your_key_here"
   ```
3. Reload: `source ~/.zshrc`

**Quick check:**

```bash
python -c "import mlx_whisper; print('mlx_whisper ok')"
```

**To activate the venv in future sessions:**

```bash
source /Users/sarah/dev/transcribe/venv/bin/activate
```

The large-v3-turbo model (~800MB) downloads automatically on first run of a transcription script.



## Working Notes

### Summarization — what we tried and what we learned (April 2026)

**Goal:** automate summarization of D&D session transcripts into a formatted Discord-ready event log (emoji scene headers + bullet points).

#### Local models tested (all via Ollama)

| Model | Result |
|-------|--------|
| **qwen3:8b** | Wrote fiction, invented events, ignored formatting entirely |
| **gemma3:12b** | Completely ignored all instructions and produced creative writing analysis |
| **llama3.1:8b** | Still ignored instructions; produced character summaries instead of event logs |

#### Root causes identified

- **Gemma 3 doesn't support the `system` role.** It was only trained on `user`/`model` roles, so our system prompt was silently discarded from the start. Additionally, Gemma 3 is specifically optimized for creative writing and actively fights restrictive formatting instructions.
- **8B–12B models can't reliably follow strict format instructions on long transcripts.** Session transcripts are 30–60K characters. Small models lose track of format rules from early in the prompt once there's that much content between the instructions and the output. Instruction-following ability scales with model size — you'd need 70B+ locally for reliable results, which requires ~40GB RAM (not feasible on a 16GB Mac).

#### Prompt engineering learnings

Getting the format right required several iterations even with a capable model. Things that helped:

- **Split system/user messages** — rules in the `system` role carry more weight than burying them in the user message
- **Show a worked example** in the prompt rather than just describing the format abstractly
- **Name the forbidden outputs explicitly** — listing specific words like "analysis", "dynamics", "themes", "suggestions" is more effective than saying "don't add commentary"
- **End with a reminder** — repeating the core instruction just before the transcript ends (where the model starts generating) helps it stay on track with long inputs
- **Low temperature** (`0.1`) reduces creative drift

#### Current solution: Groq free tier ✅

Both `dnd_summarize.py` and `dnd_transcribe-summarize.py` now call the **Groq API** with `llama-3.3-70b-versatile`. Groq is free for reasonable use (one session/week is nowhere near the rate limits), fast (~40 seconds for summarization), and the 70B model has the instruction-following capability the task needs. The scripts still run locally — Groq just handles the model inference. Confirmed working in testing April 2026.

