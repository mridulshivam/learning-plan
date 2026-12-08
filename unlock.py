import os
import re
import daily

tracks = daily.load()
total_days = max(len(v) for v in tracks.values())

with open("current_day.txt", "r") as f:
    current_day = int(f.read().strip())

if current_day > total_days:
    print(f"All {total_days} study days already completed!")
    raise SystemExit(0)

unlocked = False
while current_day <= total_days:
    pattern = re.compile(rf"^day[-_ ]?0*{current_day}\.(md|pdf)$", re.IGNORECASE)
    note_file = None

    if os.path.isdir("notes"):
        for fname in os.listdir("notes"):
            if pattern.match(fname):
                note_file = os.path.join("notes", fname)
                break

    min_bytes = 1024 if (note_file and note_file.lower().endswith(".pdf")) else 50
    if note_file and os.path.getsize(note_file) > min_bytes:
        print(f"Found {note_file}. Unlocked Day {current_day + 1}!")
        current_day += 1
        unlocked = True
    else:
        break

if unlocked:
    with open("current_day.txt", "w") as f:
        f.write(str(current_day))
else:
    print(f"Waiting for Day {current_day} notes (.md > 50 bytes or .pdf > 1 KB) in notes/.")
