import os
import re

import daily

tracks = daily.load()
sched = daily.build_schedule(tracks)
total_days = len(sched)

with open("current_day.txt", "r") as f:
    current_day = int(f.read().strip())

if current_day > total_days:
    print(f"All {total_days} study days already completed!")
    raise SystemExit(0)

index_path = "NOTES_INDEX.md"
if not os.path.exists(index_path):
    with open(index_path, "w", encoding="utf-8") as f:
        f.write("# Study Notes Index\n\n| Day | Note File | Topics Covered |\n|---|---|---|\n")

unlocked = False

while current_day <= total_days:
    pattern = re.compile(rf"^day[-_ ]?0*{current_day}\.(md|pdf)$", re.IGNORECASE)
    note_file = None
    fname_found = None

    if os.path.isdir("notes"):
        for fname in os.listdir("notes"):
            if pattern.match(fname):
                note_file = os.path.join("notes", fname)
                fname_found = fname
                break

    min_bytes = 1024 if (note_file and note_file.lower().endswith(".pdf")) else 50

    if note_file and os.path.getsize(note_file) > min_bytes:
        topics = [
            f"**{t}:** {e['topic'] if e else 'DSA mastery: revision and new problems'}"
            for t, e in daily.day_entries(tracks, sched, current_day - 1)
        ]
        row = f"| Day {current_day} | [{fname_found}](notes/{fname_found}) | {' ; '.join(topics)} |\n"
        with open(index_path, "a", encoding="utf-8") as f:
            f.write(row)
        print(f"Found {note_file}. Logged to NOTES_INDEX.md and unlocked Day {current_day + 1}!")
        current_day += 1
        unlocked = True
    else:
        break

if unlocked:
    with open("current_day.txt", "w") as f:
        f.write(str(current_day))
else:
    print(f"Waiting for Day {current_day} notes (.md > 50 bytes or .pdf > 1 KB) in notes/.")
