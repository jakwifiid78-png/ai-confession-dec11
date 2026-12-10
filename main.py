# AI Confession Booth
import os

LINE = "My deepest secret is that half my confidence is just punctuation: I end guesses with periods so they look like facts."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(LINE)  # one sentence
