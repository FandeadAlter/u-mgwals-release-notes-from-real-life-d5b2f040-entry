"""Entry program for "Release Notes From Real Life" (make.fun).

Writes the entry line to /output/entry.txt.
"""
import os

LINE = "v2.4.1 — Fixed: the chair is no longer a wardrobe. Known issue: user still eats cereal standing over the sink. Won't fix."

# Guard the competition's limits: one line, under 160 characters.
assert "\n" not in LINE and len(LINE) <= 160, "entry line out of bounds"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
