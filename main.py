import os

ENTRY = "Mayo-butter thick sourdough outsides, fill with grated cheddar, Gruyère and mozzarella, grill covered on low heat 4 minutes, flip 3 minutes, press edges into pan-scattered cheddar for a lacy skirt."

assert "\n" not in ENTRY
assert len(ENTRY) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
print(len(ENTRY))
