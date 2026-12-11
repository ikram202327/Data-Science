import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key = os.getenv("GROK_API_KEY"))

os.makedirs("text_chuncks", exist_ok = True)

files = sorted(os.listdir("video_chuncks"))

for file in files:
    if file.lower().endswith("mp3"):
        input_file = f"video_chuncks/{file}"

        output_name = f"{file.split(".")}.json"
        output_file = f"text_chuncks/{output_name}"

        #Skip files already created
        if os.path.exists(output_file):
            print(f"Already translated : {file}")
            continue
        print(f"Translating :{input_file}")

        #Now, The main Grok part
        with open(input_file, "rb") as audio:
            translation = client.audio.translations.create(
                file = audio,
                model = "whisper-large-v3"
            )

        with open(output_file, "w", encoding = "utf-8") as json_file:
            json.dump(
                {
            "translated_text": translation.text
            },
              json_file
            )
        print(f"Saved : {output_name}")

print("All available chuncks processed!!!")
