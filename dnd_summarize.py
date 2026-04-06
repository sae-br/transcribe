from __future__ import annotations

import os
from datetime import datetime
from pathlib import Path

from groq import Groq

# Summarizes an existing transcript file into two Discord-ready posts.
#
# Before running:
#   1. Activate the venv:  source /Users/sarah/dev/transcribe/venv/bin/activate
#   2. Make sure GROQ_API_KEY is in ~/.zshrc (one-time setup — already done)
#   3. Update the input_transcript path below to point to your transcript file

input_transcript = Path("~/Downloads/HS2026-sample.txt").expanduser()  # Update this path and filename

if not input_transcript.exists():
    raise FileNotFoundError(
        f"Transcript file not found: {input_transcript}\n"
        "Tip: make sure the filename and extension match exactly, and that the path is correct."
    )

output_summary_part1 = input_transcript.with_name(f"{input_transcript.stem.removesuffix('_transcript')}_summary_part1.txt")
output_summary_part2 = input_transcript.with_name(f"{input_transcript.stem.removesuffix('_transcript')}_summary_part2.txt")

start_time = datetime.now()
print(f"📝 Generating session summary... (started {start_time.strftime('%H:%M:%S')})")

with open(input_transcript, "r", encoding="utf-8") as f:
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
print(f"\n⏱  Completed at {end_time.strftime('%H:%M:%S')} (took {int(elapsed.total_seconds())}s)")
print("\n🚀 Your D&D session is summarized! You can now post both parts in Discord.")
