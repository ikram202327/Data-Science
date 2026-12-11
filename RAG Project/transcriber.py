import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key = os.getenv("GROQ_API_KEY"))

with open("video_chuncks/1_Installing VS Code & How Websites Work _chunk_000.mp3", "rb") as audio:
    translation = client.audio.translations.create(
        file = audio,
        model = "whisper-large-v3",
        response_format="verbose_json"
)

print(translation)
os.makedirs("textc", exist_ok = True)

import json

# with open("textc/chunk1.json", "w") as js:
#     json.dump( translation,js)

print("Translation saved successfully!")
segments = []

for segment in translation.segments:
    segments.append({
        "start": segment["start"],
        "end": segment["end"],
        "text": segment["text"]
    })

with open("textc/chunk1.json", "w", encoding="utf-8") as js:
    json.dump(
        segments,
        js,
        ensure_ascii=False,
        indent=4
    )

