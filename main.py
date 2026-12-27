import os

ENTRY = "You drool on me, punch me flat at 3 a.m., then flip me for the cool side like I am a pancake with feelings."
assert len(ENTRY) <= 160
assert "\n" not in ENTRY
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")
except OSError:
    with open("./entry.txt", "w") as f:
        f.write(ENTRY + "\n")
print(ENTRY)
