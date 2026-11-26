import os

LABEL = "Ceremonial trident, c. 2024. Priests speared food offerings upon its four prongs, ate the god's share themselves, then reverently discarded the sacred weapon after a single use."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LABEL)

try:
    with open(os.path.join(os.path.dirname(__file__), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LABEL)
except OSError:
    pass
