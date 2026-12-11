import os
import subprocess

files = os.listdir("audio")

os.makedirs("chuncks", exist_ok = True)

for file in files:
    if file.lower().endswith(".mp3"):
        input_file = f"audio/{file}"
        output_name = file.split(".")[0]
        output_file = f"chuncks/{output_name}_chunk_%03d.mp3"
        
        #ffmpeg part 
        subprocess.run([
            "ffmpeg",
            "-i",
            input_file,
            '-f', 'segment',
            "-segment_time", "300",
            "-c", "copy",
            output_file
        ], check = True)
        print(f"Completed: {file}")

print("5-min chuncking of all files completed!!!")