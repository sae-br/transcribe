import os
import subprocess
import json
from glob import glob
from tqdm import tqdm
from faster_whisper import WhisperModel

# --- Helper: Get audio duration in seconds using ffmpeg ---
def get_audio_duration(path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration", "-of", "json", path],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT
    )
    return float(json.loads(result.stdout)['format']['duration'])

# --- Find the latest .m4a file in the Downloads folder ---
print("🔄 Locating .m4a file to transcribe...")
folder = "/Users/YOURUSERNAME/Downloads" # !! Change this to your Downloads folder pat
audio_files = sorted(glob(os.path.join(folder, "*.m4a")), key=os.path.getmtime, reverse=True)

if not audio_files:
    print("❌ No .m4a files found; check your folder and path.")
    exit()

input_audio = audio_files[0]
output_transcript = input_audio.replace(".m4a", "_transcript.txt")
print(f"⏳ Transcribing {os.path.basename(input_audio)}...")
print("Determining audio duration...")

# --- Load Whisper model ---
model = WhisperModel("medium", device="cpu", compute_type="float32")

# --- Estimate duration before transcription begins ---
duration = get_audio_duration(input_audio)
segments, _ = model.transcribe(input_audio)

# --- Transcribe and track progress based on segment duration ---
with open(output_transcript, "w", encoding="utf-8") as f:
    progress = tqdm(total=duration, desc="Transcribing", unit="sec")
    for segment in segments:
        f.write(segment.text + "\n")
        progress.update(segment.end - segment.start)
    progress.close()

print(f"✅ Transcript saved to {output_transcript}")