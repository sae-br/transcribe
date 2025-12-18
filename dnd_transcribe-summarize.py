import os
from faster_whisper import WhisperModel
from gpt4all import GPT4All
import textwrap

# This version combines transcription and summarizing into 2 outputs. Currently I'm not 
# satisfied with the summarization so while it works (last I checked) I just feed the
# transcript into another summarizing GPT after transcribing with dnd_transcribe.py

# Define input/output paths
input_audio = "/Users/sarah/Downloads/HS2025-02-24.m4a"  # Change to actual file path
output_transcript = input_audio.replace(".m4a", "_transcript.txt")
output_summary_part1 = input_audio.replace(".m4a", "_summary_part1.txt")
output_summary_part2 = input_audio.replace(".m4a", "_summary_part2.txt")

# 1️⃣ Transcribe the session
print("⏳ Transcribing session... This will take some time.")
model = WhisperModel("medium", device="cpu")  # Use "mps" if Metal is supported on Mac
segments, _ = model.transcribe(input_audio)

# Save the transcript
with open(output_transcript, "w", encoding="utf-8") as f:
    for segment in segments:
        f.write(segment.text + "\n")

print(f"✅ Transcript saved: {output_transcript}")

# 2️⃣ Generate a structured, chronological summary using GPT4All (handling long transcripts)
print("\n📝 Generating structured session summary using GPT4All...")

# Load transcript for summarization
with open(output_transcript, "r", encoding="utf-8") as f:
    transcript_text = f.read()

# Split transcript into chunks of ~1800 tokens (GPT4All supports 2048 tokens max)
chunk_size = 1800  # Leave some buffer
transcript_chunks = textwrap.wrap(transcript_text, chunk_size)

# Load GPT4All model using manually downloaded model file
model_path = os.path.expanduser("~/.gpt4all/mistral-7b-instruct-v0.2.Q5_0.gguf")  # Update with actual filename
model = GPT4All(model_path)

# Generate summaries for each chunk
summaries = []
for i, chunk in enumerate(transcript_chunks):
    print(f"🔄 Summarizing chunk {i+1}/{len(transcript_chunks)}...")

    prompt = f"""
    You are summarizing a D&D session transcript. **Only summarize what is explicitly stated—do NOT add or infer any details.**

    🔹 **Strictly follow these rules:**
    - **Do NOT introduce new characters, events, or interpretations.**
    - **List events as bullet points (- ) in clear, factual language.**
    - **Summarize in the order events happened.**

    Here is an exact section of the session. **Only summarize what is present—do NOT add anything extra.**

    {chunk}
    """

    summary_chunk = model.generate(prompt, max_tokens=1800).strip()
    summaries.append(summary_chunk)

# Combine summaries into final structured summary
final_summary = "\n\n".join(summaries)

# 3️⃣ Format the summary for Discord readability
print("\n📌 Formatting the summary for Discord...")

discord_prompt = f"""
Format the following structured D&D session summary for Discord:
- Use bullet points (- ) for each event.
- Use relevant emojis for clarity (⚔️ combat, 🎭 roleplay, 🎲 dice rolls, 💡 clever ideas, 🔥 dramatic events).
- Ensure readability and avoid long paragraphs.

{final_summary}
"""

discord_ready_summary = model.generate(discord_prompt, max_tokens=4000).strip()

# Split into two Discord-friendly posts
summary_parts = [discord_ready_summary[:2000], discord_ready_summary[2000:4000]]

# Save both summary parts
with open(output_summary_part1, "w", encoding="utf-8") as f:
    f.write(summary_parts[0])

with open(output_summary_part2, "w", encoding="utf-8") as f:
    f.write(summary_parts[1])

print(f"\n✅ Summary Part 1 saved: {output_summary_part1}")
print(f"✅ Summary Part 2 saved: {output_summary_part2}")
print("\n🚀 Your D&D session is summarized! You can now post both parts in Discord.")
