import os

LINE = "2:11 AM: You just bought a sword. A SWORD. I have $18.04 left, so you'd better use it to defend us from rent on Friday."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
