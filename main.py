import os

ENTRY = "Years jingling against coins and lint, blamed for every sticky lock, never thanked, while the spare key gets all the trust—so I sit in on the hallway table until I get an apology."

os.makedirs("/output", exist_ok=True)
path = "/output/entry.txt"
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
print(ENTRY)
