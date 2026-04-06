from __future__ import annotations

import os
from datetime import datetime
from pathlib import Path

import mlx_whisper
from groq import Groq

# Transcribes an audio file then summarizes it into two Discord-ready posts.
#
# Before running:
#   1. Activate the venv:  source /Users/sarah/dev/transcribe/venv/bin/activate
#   2. Make sure GROQ_API_KEY is in ~/.zshrc (one-time setup)
#   3. Update the input_audio path below to point to your audio file

input_audio = Path("~/Downloads/HS2026-03-31.m4a").expanduser()  # Update this path and filename

if not input_audio.exists():
    raise FileNotFoundError(
        f"Input audio file not found: {input_audio}\n"
        "Tip: make sure the filename and extension match exactly, and that the path is correct."
    )

output_transcript = input_audio.with_name(f"{input_audio.stem}_transcript.txt")
output_summary_part1 = input_audio.with_name(f"{input_audio.stem}_summary_part1.txt")
output_summary_part2 = input_audio.with_name(f"{input_audio.stem}_summary_part2.txt")

# 1️⃣ Transcribe using Apple Silicon GPU via MLX
start_time = datetime.now()
print(f"⏳ Transcribing session... (started {start_time.strftime('%H:%M:%S')}, takes ~20 minutes for a 2hr session)")

result = mlx_whisper.transcribe(
    str(input_audio),
    path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
)

with open(output_transcript, "w", encoding="utf-8") as f:
    for segment in result["segments"]:
        f.write(segment["text"].strip() + "\n")

transcribe_done = datetime.now()
print(f"✅ Transcript saved: {output_transcript} (took {int((transcribe_done - start_time).total_seconds())}s)")

# 2️⃣ Summarize using Groq API with llama-3.3-70b-versatile
print(f"\n📝 Generating session summary... (started {transcribe_done.strftime('%H:%M:%S')})")

with open(output_transcript, "r", encoding="utf-8") as f:
    transcript_text = f.read()

system_prompt = """You are a mechanical event-extraction tool. Given a raw audio transcript, you output a formatted event log and nothing else. You do not analyse, interpret, comment, or ask questions. You only extract and list what happened."""

user_prompt = f"""TASK: Extract the events from this D&D session transcript and output them as a formatted event log.

OUTPUT FORMAT — every line must be one of these two types, nothing else:

  Type 1 (scene header):  [emoji] **[short scene title]**
  Type 2 (event bullet):  * [one past-tense sentence describing what happened]

Blank lines between scenes. That is the entire output. No other lines are permitted.

EXAMPLE OUTPUT:
🏢 **Arrival at the Castle**
* Pretty stepped out of the carriage first and looked around for someone to check in with.
* Alcedo arrived next, fluttering out despite having come by carriage.
* Gimble descended last and the group gathered outside the front doors.

🎭 **The Interview Begins**
* A receptionist named Mildred collected their names and sent them to a waiting room.
* The party was served dinner by a cheerful woman named Marge.

HARD RULES — if your output contains any of the following, you have produced the wrong thing:
* The word "analysis", "dynamics", "themes", "directions", "suggestions", "roleplay", "tone", "narration"
* A sentence addressed to the reader (e.g. "Here is...", "I hope...", "Let me know...")
* Any heading other than a scene header (e.g. "Character Analysis:", "Summary:", "Notes:")
* Any bullet that is not a plain past-tense event

Character names: Gimble (he/him), Alcedo (she/her), Pretty (she/her), Dymphna-Daisy Mushroomcap (she/her)

Transcript:

{transcript_text}

---
REMINDER: Output ONLY the formatted event log. Every line must be either a scene header ([emoji] **[title]**) or an event bullet (* past-tense sentence). No analysis, no commentary, no preamble. Target 3500-4000 characters. Start your response with the first scene header."""

client = Groq(api_key=os.environ["GROQ_API_KEY"])

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ],
    temperature=0.1,
    max_tokens=1500,
)
summary = response.choices[0].message.content.strip()

# Split into two Discord-friendly posts at a clean line boundary near the midpoint
midpoint = len(summary) // 2
split_at = summary.rfind("\n", 0, midpoint + 200)
if split_at == -1:
    split_at = midpoint

part1 = summary[:split_at].strip()
part2 = summary[split_at:].strip()

with open(output_summary_part1, "w", encoding="utf-8") as f:
    f.write(part1)

with open(output_summary_part2, "w", encoding="utf-8") as f:
    f.write(part2)

end_time = datetime.now()
elapsed = end_time - start_time
print(f"\n✅ Summary Part 1 saved: {output_summary_part1}")
print(f"✅ Summary Part 2 saved: {output_summary_part2}")
print(f"\n⏱  Completed at {end_time.strftime('%H:%M:%S')} (total time: {int(elapsed.total_seconds())}s)")
print("\n🚀 Your D&D session is summarized! You can now post both parts in Discord.")
