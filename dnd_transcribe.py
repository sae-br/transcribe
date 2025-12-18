from faster_whisper import WhisperModel

# Set input and output paths
input_audio = "/path/audiofile.m4a" # Update this path
output_transcript = input_audio.replace(".m4a", "_transcript.txt")

# Transcribe the audio
print("⏳ Transcribing session...")
model = WhisperModel("medium", device="cpu")
segments, _ = model.transcribe(input_audio)

# Write plain transcript to file
with open(output_transcript, "w", encoding="utf-8") as f:
    f.write("".join([segment.text + "\n" for segment in segments]))

# This WILL take a while (could be 2hrs for a 3hr audio file)

print(f"✅ Transcript saved: {output_transcript}")
