"""Write the one-sentence alarm clock excuse entry to /output/entry.txt."""
import os

LINE = "My alarm didn't fail, it went on strike at 5:59 demanding fewer snoozes, and negotiations ran until 9:12."
OUTPUT = "/output/entry.txt"

if not (LINE.strip() and len(LINE) <= 280 and "\n" not in LINE):
    raise SystemExit("line breaks the gate: 1 to 280 characters, one line")
os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
with open(OUTPUT, "w", encoding="utf-8", newline="") as handle:
    handle.write(LINE)
print(LINE)
