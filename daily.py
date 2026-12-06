#!/usr/bin/env python3
"""Daily learning plan: Python, AI/ML, PostgreSQL, DSA (LeetCode in C++ and Python).

  python daily.py                   today's plan (emailed if SMTP_USER and SMTP_PASS are set)
  python daily.py --date 2027-01-15 preview any day
  python daily.py --syllabus        write SYLLABUS.md with every module and topic dated
"""
import argparse
import os
import re
import smtplib
from bisect import bisect_left
from datetime import date, datetime, timedelta
from email.message import EmailMessage
from pathlib import Path
from zoneinfo import ZoneInfo

START = date(2026, 12, 6)  # Day 1: Sunday 6 Dec 2026 (one-off study Sunday)
WEEK1 = date(2026, 12, 7)  # Monday that opens Week 1
EXTRA_STUDY = {START}      # Sundays that are study days
# Exams, holidays, travel: the curriculum pauses on these dates and the end date moves back.
BREAKS = [
    # (date(2027, 4, 20), date(2027, 5, 5)),
]
HERE = Path(__file__).parent
ORDER = ["PYTHON", "ML", "SQL", "DSA"]
TITLES = {
    "PYTHON": "PYTHON",
    "ML": "AI / ML",
    "SQL": "POSTGRESQL",
    "DSA": "DSA - LeetCode (C++ and Python)",
}
DEFAULT_SPAN = {"ML": 2}  # ML topics: day 1 LEARN, day 2 BUILD (override with [1d])
PRACTICE = {
    "PYTHON": "Practice: write 3 snippets using today's concept, then do 1 Exercism "
              "(Python track) exercise or rewrite an old script with it.",
    "SQL": "Practice: 3 queries on today's topic from pgexercises.com, LeetCode Database "
           "(choose PostgreSQL) or DataLemur. Run EXPLAIN ANALYZE on at least one.",
    "DSA": "Solve each in C++ first, then re-solve at least one in Python. Fewer than 3 listed? "
           "Add one from the topic's LeetCode tag. Stuck 30 min? Read the editorial, then "
           "re-implement from scratch tomorrow. Log time and mistakes.",
}
ML_PARTS = [
    "LEARN day: read the resource, derive the math on paper, write a 5-line summary and 3 flashcards.",
    "BUILD day: implement from scratch (NumPy/PyTorch), compare with the library version, "
    "push the notebook to GitHub.",
]
TAIL = {
    "PYTHON": "Python track complete. Use this slot for capstone code, packaging a library, "
              "or your open-source contribution.",
    "SQL": "SQL track complete. Do 2 Hard SQL problems (DataLemur / StrataScratch) or tune "
           "queries in your capstone database.",
    "ML": "ML syllabus complete. Specialization sprint: Kaggle, paper replication, open-source PRs.",
}


def is_off(d):
    if d in EXTRA_STUDY:
        return False
    return d.weekday() == 6 or any(a <= d <= b for a, b in BREAKS)


def build_calendar(n=900):
    days, d = [], START
    while len(days) < n:
        if not is_off(d):
            days.append(d)
        d += timedelta(days=1)
    return days


CAL = build_calendar()


def load():
    tracks = {t: [] for t in ORDER}
    mod = None
    text = (HERE / "curriculum.txt").read_text(encoding="utf-8")
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith(";"):
            continue
        if line.startswith("#"):
            track, name, res = [x.strip() for x in line[1:].split("|", 2)]
            mod = (track, name, res)
            continue
        span = DEFAULT_SPAN.get(mod[0], 1)
        m = re.search(r"\s*\[(\d)d\]$", line)
        if m:
            span, line = int(m.group(1)), line[: m.start()]
        topic, _, probs = line.partition(" :: ")
        problems = [p.strip() for p in probs.split(";") if p.strip()]
        for part in range(span):
            tracks[mod[0]].append(dict(module=mod[1], resources=mod[2], topic=topic.strip(),
                                       problems=problems, part=part, span=span))
    return tracks


def block(track, e):
    tag = f" (part {e['part'] + 1}/{e['span']})" if e["span"] > 1 else ""
    out = [f"== {TITLES[track]} | {e['module']} ==", f"Today: {e['topic']}{tag}",
           f"Resources: {e['resources']}"]
    if track == "ML":
        out.append(ML_PARTS[e["part"]] if e["span"] == 2 else
                   "Single-day topic: learn and build in one sitting; push code and notes to GitHub.")
    elif track == "DSA":
        out += ["Solve:"] + [f"  - LC {p}" for p in e["problems"]] + [PRACTICE["DSA"]]
    else:
        out.append(PRACTICE[track])
    return "\n".join(out)


def dsa_revision(tracks, idx):
    base = tracks["DSA"]
    e = base[(idx - len(base)) % len(base)]
    redo = "; ".join(f"LC {p}" for p in e["problems"]) or "your notes for this pattern"
    return (f"== {TITLES['DSA']} | Mastery phase ==\nRevisit: {e['topic']}\n"
            f"Redo cold in the other language: {redo}\n"
            "Then solve 3 NEW problems (Medium/Hard) on this pattern: LeetCode tag, "
            "NeetCode 150 / Striver sheets, or Google/Amazon company lists.")


def review(tracks, today):
    lines = ["== SUNDAY REVIEW DAY ==", "This week you covered:"]
    for t in ORDER:
        week = [i for i, d in enumerate(CAL) if today - timedelta(days=7) <= d < today]
        topics = list(dict.fromkeys(tracks[t][i]["topic"] for i in week if i < len(tracks[t])))
        if topics:
            lines.append(f"- {TITLES[t]}: " + "; ".join(topics))
    lines += ["", "Do today (about 3 hours):",
              "1. Redo this week's 3 hardest problems from scratch, no notes.",
              "2. Go through your flashcards and fix the gaps listed above.",
              "3. LeetCode weekly contest, then upsolve the one you missed.",
              "4. Read 1 paper or engineering blog post and write a 5-line summary.",
              "5. Commit and push notes and code."]
    return "\n".join(lines)


def send_email(subject, body):
    user, pwd = os.environ.get("SMTP_USER"), os.environ.get("SMTP_PASS")
    if not (user and pwd):
        return False
    msg = EmailMessage()
    msg["Subject"], msg["From"], msg["To"] = subject, user, os.environ.get("MAIL_TO") or user
    msg.set_content(body)
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as s:
        s.login(user, pwd)
        s.send_message(msg)
    return True


def write_syllabus(tracks, total, end):
    out = ["# Learning syllabus", "",
           f"Start {START:%a %d %b %Y}, end {end:%a %d %b %Y}, {total} study days "
           "(Mon-Sat; Sundays are review days).", ""]
    for t in ORDER:
        out += ["", f"## {TITLES[t]}"]
        cur = None
        for i, e in enumerate(tracks[t]):
            if e["module"] != cur:
                cur = e["module"]
                last = max(j for j, x in enumerate(tracks[t]) if x["module"] == cur)
                out += ["", f"### {cur}: {CAL[i]:%d %b %Y} to {CAL[last]:%d %b %Y}",
                        f"Resources: {e['resources']}", ""]
            if e["part"] == 0:
                extra = f" ({e['span']} days)" if e["span"] > 1 else ""
                probs = (" | " + "; ".join(e["problems"])) if e["problems"] else ""
                out.append(f"- {CAL[i]:%d %b}: {e['topic']}{extra}{probs}")
    (HERE / "SYLLABUS.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote SYLLABUS.md ({total} study days, ends {end:%a %d %b %Y})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date")
    ap.add_argument("--syllabus", action="store_true")
    a = ap.parse_args()

    tracks = load()
    total = max(len(v) for v in tracks.values())
    end = CAL[total - 1]
    if a.syllabus:
        return write_syllabus(tracks, total, end)

    today = date.fromisoformat(a.date) if a.date else datetime.now(ZoneInfo("Asia/Kolkata")).date()
    if today < START:
        return print(f"Your plan starts on {START:%A %d %b %Y}.")
    if today > end:
        return print(f"Course complete (ended {end:%d %b %Y}). Specialize, build, ship.")

    idx = bisect_left(CAL, today)  # study days completed before today
    left = max(0, total - idx - (0 if is_off(today) else 1))
    if is_off(today) and today.weekday() != 6:
        body = "Break day. No tasks; the plan resumes on the next study day and the end date has moved."
        head = "Break day"
    elif is_off(today):
        body, head = review(tracks, today), f"Week {(today - WEEK1).days // 7 + 1} review"
    else:
        parts = []
        for t in ORDER:
            if idx < len(tracks[t]):
                parts.append(block(t, tracks[t][idx]))
            elif t == "DSA":
                parts.append(dsa_revision(tracks, idx))
            else:
                parts.append(f"== {TITLES[t]} ==\n{TAIL[t]}")
        body, head = "\n\n".join(parts), f"Day {idx + 1}/{total}"
    footer = f"\n\n-- {today:%A %d %b %Y} | course ends {end:%d %b %Y} | {left} study days left"
    subject = f"{head} | {today:%a %d %b}"
    print(subject + "\n\n" + body + footer)
    if send_email(subject, body + footer):
        print("\n[email sent]")


if __name__ == "__main__":
    main()
