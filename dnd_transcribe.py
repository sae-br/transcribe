from __future__ import annotations

from pathlib import Path

import mlx_whisper

# Set input and output paths
# NOTE: "~" is not automatically expanded, so we expand it ourselves.
input_audio = Path("~/Downloads/HS2025-11-19.m4a").expanduser()  # Update this path and filename

if not input_audio.exists():
    raise FileNotFoundError(
        f"Input audio file not found: {input_audio}\n"
        "Tip: make sure the filename and extension match exactly, and that the path is correct."
    )

output_transcript = input_audio.with_name(f"{input_audio.stem}_transcript.txt")

# Transcribe using Apple Silicon GPU via MLX (large-v3-turbo: better accuracy than medium, ~7x faster than CPU)
print("⏳ Transcribing session...")

result = mlx_whisper.transcribe(
    str(input_audio),
    path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
)

# Write plain transcript to file
with open(output_transcript, "w", encoding="utf-8") as f:
    for segment in result["segments"]:
        f.write(segment["text"].strip() + "\n")

print(f"✅ Transcript saved: {output_transcript}")
