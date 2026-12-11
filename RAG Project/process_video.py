import os
# import pandas as pd
import subprocess
files = os.listdir("videos")
# print(files)
file_n = []
lec = []
for file in files:
    # print(file) 
    tutorial_number = file.split(".")[0].split("#")[1]
    file_name = file.split(",")[0]
    # print(tutorial_number, file_name)
    # file_n.append(file_name)
    # lec.append(int(tutorial_number))
    subprocess.run(["ffmpeg", "-i", f"videos/{file}", f"audio/{tutorial_number}_{file_name}.mp3"])

# print(type(lec))
# df = pd.DataFrame({"lec_no": lec ,
#                   'file_name' : file_n})
# df = df.sort_values("lec_no")
# print(df)