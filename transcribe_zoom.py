import os
from faster_whisper import WhisperModel


# This version aimed to improve the quality of the actual transcription.

# Define input and output file paths
input_audio = "/path/inputfile.m4a"  # Change this to your actual file path
output_text = input_audio.replace(".m4a", "_transcript.txt")

# Load Faster-Whisper model (adjust model size if needed)
model = WhisperModel("medium", device="cpu")  # Faster-Whisper does not support MPS

# Transcribe the audio
print("⏳ Transcribing... This may take a while.")
segments, _ = model.transcribe(input_audio)

# Write the transcript to a file with real-time updates
with open(output_text, "w", encoding="utf-8") as f:
    for segment in segments:
        timestamp = f"[{segment.start:.2f}s - {segment.end:.2f}s]"  # Show timestamps
        line = f"{timestamp} {segment.text}\n"
        print(line.strip())  # Print each line to the terminal in real-time
        f.write(line)

print(f"\n✅ Transcription complete! Saved to: {output_text}")

import re

# Load the transcript
with open(output_text, "r", encoding="utf-8") as f:
    transcript = f.readlines()

# Clean up transcript
def clean_text(text):
    # Remove common filler words
    fillers = ["um", "uh", "like", "you know", "so", "well"]
    for filler in fillers:
        text = re.sub(rf"\b{filler}\b", "", text, flags=re.IGNORECASE)

    # Fix spacing and punctuation
    text = re.sub(r"\s+", " ", text)  # Remove extra spaces
    text = re.sub(r"([.!?])([A-Z])", r"\1 \2", text)  # Ensure spacing after punctuation

    return text.strip()

# Process the transcript
formatted_transcript = "\n\n".join(clean_text(line) for line in transcript if line.strip())

# Save the cleaned transcript
formatted_output_text = output_text.replace("_transcript.txt", "_formatted.txt")
with open(formatted_output_text, "w", encoding="utf-8") as f:
    f.write(formatted_transcript)

print(f"✅ Transcript cleaned & formatted! Saved to: {formatted_output_text}")
