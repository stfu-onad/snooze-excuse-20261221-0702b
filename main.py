import os

LINE = "Alarm, please — five more minutes; I just got promoted in my dream and need to see if the raise finally covers rent."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
