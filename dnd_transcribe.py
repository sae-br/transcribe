from __future__ import annotations

from pathlib import Path

from faster_whisper import WhisperModel

# Set input and output paths
# NOTE: "~" is not automatically expanded by faster-whisper/PyAV, so we expand it ourselves.
input_audio = Path("~/Downloads/filename.m4a").expanduser()  # Update this path and filename

if not input_audio.exists():
    raise FileNotFoundError(
        f"Input audio file not found: {input_audio}\n"
        "Tip: make sure the filename and extension match exactly, and that the path is correct."
    )

output_transcript = input_audio.with_name(f"{input_audio.stem}_transcript.txt")

# Transcribe the audio
print("⏳ Transcribing session...")

# 'medium' on CPU will be slow; warning about float16->float32 on CPU is normal.
model = WhisperModel("medium", device="cpu")
segments, _ = model.transcribe(str(input_audio))

# Write plain transcript to file
with open(output_transcript, "w", encoding="utf-8") as f:
    for segment in segments:
        f.write(segment.text.strip() + "\n")

# This WILL take a while (could be 2hrs for a 3hr audio file)
print(f"✅ Transcript saved: {output_transcript}")
