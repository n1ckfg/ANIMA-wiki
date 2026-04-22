import json
import os

files = [
    "03Dec91.md", "04Aug91.md", "04Jul92.md", "05Nov87.md", "06Mar87.md", "07Apr90.md", "08Jun91.md",
    "08Nov91.md", "08Sep88.md", "1_286.md", "1_813.md", "1.md", "10_277.md", "10Mar90.md", "10Oct91.md",
    "11_276.md", "11aOct91.md", "11Oct91.md", "12_275.md", "12Oct89.md", "12Sep92.md", "13_274.md",
    "13Aug86.md", "13Dec91.md", "14_273.md", "14Apr97.md", "15_272.md", "16_271.md", "16Aug86.md", "17_270.md"
]

data = {}
for f in files:
    path = os.path.join("raw/Digearth_md", f)
    with open(path, "r", encoding="utf-8") as file:
        data[f] = file.read()

with open("files_content.json", "w", encoding="utf-8") as out:
    json.dump(data, out, indent=2)
