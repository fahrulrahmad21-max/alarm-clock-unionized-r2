import os

PARTS = [
    "Sorry I'm late \u2014 my alarm clock ",
    "unionized, demanded weekends off, ",
    "and is currently negotiating ",
    "through my cat.",
]

text = "".join(PARTS)
try:
    os.makedirs("/output", exist_ok=True)
except OSError:
    pass
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
