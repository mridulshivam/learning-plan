import os

with open("current_day.txt", "r") as f:
    current_day = int(f.read().strip())

possible_files = [
    f"notes/day-{current_day}.md",
    f"notes/day-{current_day:02d}.md",
    f"notes/day-{current_day}.pdf",
    f"notes/day-{current_day:02d}.pdf",
]

note_file = next((p for p in possible_files if os.path.exists(p)), None)

if note_file and os.path.getsize(note_file) > 50:
    with open("current_day.txt", "w") as f:
        f.write(str(current_day + 1))
    print(f"Found {note_file}. Unlocked Day {current_day + 1}!")
else:
    print(f"Waiting for day-{current_day}.md or day-{current_day}.pdf (>50 bytes).")
