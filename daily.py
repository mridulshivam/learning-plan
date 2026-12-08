#!/usr/bin/env python3
"""Daily learning plan: Python, AI/ML, PostgreSQL, DSA (LeetCode in C++ and Python).

  python daily.py                   today's plan (emailed if SMTP_USER and SMTP_PASS are set)
  python daily.py --date 2027-01-15 preview any day
  python daily.py --syllabus        write SYLLABUS.md with every module and topic dated
"""
import argparse
import html as H
import os
import re
import smtplib
from bisect import bisect_left
from datetime import date, datetime, timedelta
from email.message import EmailMessage
from pathlib import Path
from urllib.parse import quote_plus
from zoneinfo import ZoneInfo

START = date(2026, 12, 6)  # Day 1: Sunday 6 Dec 2026 (one-off study Sunday)
WEEK1 = date(2026, 12, 7)  # Monday that opens Week 1
EXTRA_STUDY = {START}      # Sundays that are study days
# Exams, holidays, travel: the curriculum pauses on these dates and the end date moves back.
BREAKS = [
    # (date(2027, 4, 20), date(2027, 5, 5)),
]
HERE = Path(__file__).parent
ORDER = ["PYTHON", "SQL", "ML", "DSA"]
TITLES = {"PYTHON": "PYTHON", "SQL": "POSTGRESQL", "ML": "AI / ML", "DSA": "DSA (C++ AND PYTHON)"}
DEFAULT_SPAN = {"ML": 2}  # ML topics: day 1 LEARN, day 2 BUILD (override with [1d])
ITEMS_TITLE = {"PYTHON": "Questions to solve", "SQL": "Small project / hands-on work",
               "DSA": "LeetCode problems to solve"}
TIPS = {
    "PYTHON": "Write each answer as a runnable .py file and commit it to your repo.",
    "SQL": "Keep the work as a commented .sql file in your repo. Run EXPLAIN ANALYZE on at least one query.",
    "DSA": "Solve each in C++ first, then re-solve at least one in Python. Stuck 30 min? Read the "
           "editorial, then re-implement from scratch tomorrow. Log time and mistakes.",
}
ML_PARTS = [
    "LEARN day: read the resource, derive the math on paper, write a 5-line summary and 3 flashcards.",
    "BUILD day (mini project): implement this from scratch in NumPy or PyTorch, compare with the "
    "library version, and push the notebook to GitHub.",
]
REVTIP = {
    "PYTHON": "Spend the rest of the slot on your capstone, a library you are packaging, or an open-source contribution.",
    "SQL": "Then do 2 Hard SQL problems (DataLemur / StrataScratch) or tune queries in your capstone database.",
}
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
    cnt = {}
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
            cnt[mod[:2]] = cnt.get(mod[:2], 0) + 1
            tracks[mod[0]].append(dict(module=mod[1], resources=mod[2], topic=topic.strip(),
                                       problems=problems, part=part, span=span, mday=cnt[mod[:2]]))
    for t, v in tracks.items():
        for e in v:
            e["mlen"] = cnt[(t, e["module"])]
    return tracks


def load_courses():
    c = {}
    p = HERE / "courses.txt"
    if p.exists():
        for raw in p.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith(";"):
                continue
            tr, mod, frm, title, query, note = [x.strip() for x in line.split("|", 5)]
            c.setdefault((tr, mod), []).append((int(frm), dict(title=title, query=query, note=note)))
    for v in c.values():
        v.sort(key=lambda z: z[0])
    return c


COURSES = load_courses()


def course_for(track, module, mday):
    segs = COURSES.get((track, module))
    if not segs:
        return None
    cur = segs[0][1]
    for frm, d in segs:
        if frm <= mday:
            cur = d
    return cur


def yt(q):
    return "https://www.youtube.com/results?search_query=" + quote_plus(q) + "&sp=EgIQAw%3D%3D"


def yt_video(q):
    return "https://www.youtube.com/results?search_query=" + quote_plus(q)


COLORS = {"PYTHON": "#2563eb", "SQL": "#0f766e", "ML": "#7c3aed", "DSA": "#ea580c"}


def lc_url(problem):
    title = problem.split(" ", 1)[1]
    slug = re.sub(r"[^a-z0-9 -]", "", title.lower()).strip().replace(" ", "-")
    return "https://leetcode.com/problems/" + re.sub(r"-+", "-", slug) + "/"


def sec(track, label=None, module="", topic="", resources="", items_title="", items=None,
        links=None, tip_title="", tip="", bullets_title="", bullets=None, course=None, pace="", search=""):
    return dict(track=track, label=label or TITLES[track], module=module, topic=topic,
                resources=resources, items_title=items_title, items=items or [], links=links or [],
                tip_title=tip_title, tip=tip, bullets_title=bullets_title, bullets=bullets or [],
                course=course, pace=pace, search=search)


def section(track, e):
    tag = f" (part {e['part'] + 1}/{e['span']})" if e["span"] > 1 else ""
    course = course_for(track, e["module"], e["mday"])
    short = re.split(r"[:(]", e["topic"])[0].strip()
    ctx = {"PYTHON": "python", "SQL": "postgresql"}.get(track, "")
    kw = dict(module=e["module"], topic=e["topic"] + tag, resources="" if course else e["resources"],
              course=course, pace=f"Module day {e['mday']} of {e['mlen']}",
              search=f"{short} {ctx} tutorial".replace("  ", " "))
    if track == "ML":
        tip = ML_PARTS[e["part"]] if e["span"] == 2 else \
            "Single-day topic: learn and build in one sitting; push code and notes to GitHub."
        return sec(track, tip_title="Today's work", tip=tip, **kw)
    if track == "DSA":
        return sec(track, items_title=ITEMS_TITLE["DSA"], links=e["problems"],
                   tip_title="How to practice", tip=TIPS["DSA"], **kw)
    return sec(track, items_title=ITEMS_TITLE[track], items=e["problems"],
               tip_title="Tip", tip=TIPS[track], **kw)


def dsa_revision(tracks, idx):
    base = tracks["DSA"]
    e = base[(idx - len(base)) % len(base)]
    return sec("DSA", module="Mastery phase", topic="Revisit: " + e["topic"],
               items_title="Redo cold in the other language", links=e["problems"],
               tip_title="Then", tip="Solve 3 NEW Medium/Hard problems on this pattern "
               "(LeetCode tag, NeetCode 150, Striver sheets, or Google/Amazon lists).")


def review_sections(tracks, today):
    week = [i for i, d in enumerate(CAL) if today - timedelta(days=7) <= d < today]
    secs = []
    for t in ORDER:
        topics = list(dict.fromkeys(tracks[t][i]["topic"] for i in week if i < len(tracks[t])))
        if topics:
            secs.append(sec(t, module="Sunday review", bullets_title="This week you covered", bullets=topics))
    secs.append(sec("DSA", label="TODAY'S CHECKLIST", module="about 3 hours", bullets_title="Do these", bullets=[
        "Redo this week's 3 hardest problems from scratch, no notes.",
        "Go through your flashcards and fix the gaps listed above.",
        "LeetCode contest this weekend, then upsolve the one you missed.",
        "Read 1 paper or engineering blog post and write a 5-line summary.",
        "Commit and push your notes and code."]))
    return secs


def render_text(head, secs, footer):
    out = [head, "=" * len(head), ""]
    for x in secs:
        out += [f"##### {x['label']} #####" + (f"  ({x['module']})" if x["module"] else "")]
        if x["topic"]:
            out.append(f"TOPIC TO LEARN: {x['topic']}")
        if x["course"]:
            out.append(f"WATCH: {x['course']['title']}  {yt(x['course']['query'])}")
            out.append(f"  {x['course']['note']}  ({x['pace']})")
        elif x["resources"]:
            out.append(f"RESOURCES: {x['resources']}")
        if x["items"] or x["links"]:
            out.append(x["items_title"].upper() + ":")
            out += [f"  {n}. {t}" for n, t in enumerate(x["items"], 1)]
            out += [f"  {n}. LC {p}  {lc_url(p)}" for n, p in enumerate(x["links"], 1)]
        if x["bullets"]:
            out.append(x["bullets_title"].upper() + ":")
            out += [f"  - {b}" for b in x["bullets"]]
        if x["tip"]:
            out.append(f"{x['tip_title'].upper()}: {x['tip']}")
        out.append("")
    out.append(footer)
    return "\n".join(out)


def linkify(text):
    t = H.escape(text)
    return re.sub(r"\b([a-z0-9-]+\.(?:com|io|org|ai))\b",
                  r'<a href="https://\1" style="color:#2563eb">\1</a>', t)


def render_html(head, secs, footer, repo):
    def lab(txt, c):
        return (f'<div style="font:700 11px Arial,sans-serif;letter-spacing:.08em;color:{c};'
                f'text-transform:uppercase;margin:12px 0 4px">{H.escape(txt)}</div>')

    cards = []
    for x in secs:
        c = COLORS[x["track"]]
        p = [f'<div style="font:800 24px Arial,sans-serif;color:{c};letter-spacing:.03em;'
             f'border-bottom:3px solid {c};padding-bottom:6px">{H.escape(x["label"])}</div>']
        if x["module"]:
            p.append(f'<div style="font:12px Arial,sans-serif;color:#64748b;margin:6px 0 0">{H.escape(x["module"])}</div>')
        if x["topic"]:
            p.append(lab("Topic to learn", c))
            p.append(f'<div style="font:600 17px/1.4 Arial,sans-serif;color:#0f172a">{H.escape(x["topic"])}</div>')
        if x["course"]:
            cs = x["course"]
            p.append(lab("Watch this (one course, stay on it)", c))
            p.append(f'<div style="font:600 15px/1.4 Arial,sans-serif"><a href="{H.escape(yt(cs["query"]))}" '
                     f'style="color:{c}">▶ {H.escape(cs["title"])}</a></div>')
            p.append(f'<div style="font:13px/1.5 Arial,sans-serif;color:#475569;margin-top:4px">{H.escape(cs["note"])}</div>')
            p.append(f'<div style="font:12px Arial,sans-serif;color:#64748b;margin-top:4px">{H.escape(x["pace"])}'
                     f' · <a href="{H.escape(yt_video(x["search"]))}" style="color:#64748b">'
                     f'topic not in the course? search YouTube</a></div>')
        elif x["resources"]:
            p.append(lab("Resources", c))
            p.append(f'<div style="font:13px/1.5 Arial,sans-serif;color:#475569">{linkify(x["resources"])}</div>')
        if x["items"]:
            li = "".join(f'<li style="margin:6px 0">{H.escape(t)}</li>' for t in x["items"])
            p.append(lab(x["items_title"], c))
            p.append(f'<ol style="margin:0;padding-left:22px;font:14px/1.5 Arial,sans-serif;color:#1e293b">{li}</ol>')
        if x["links"]:
            li = "".join(f'<li style="margin:6px 0"><a href="{lc_url(q)}" style="color:#2563eb;'
                         f'text-decoration:none">LC {H.escape(q)}</a></li>' for q in x["links"])
            p.append(lab(x["items_title"], c))
            p.append(f'<ol style="margin:0;padding-left:22px;font:14px/1.5 Arial,sans-serif">{li}</ol>')
        if x["bullets"]:
            li = "".join(f'<li style="margin:5px 0">{H.escape(b)}</li>' for b in x["bullets"])
            p.append(lab(x["bullets_title"], c))
            p.append(f'<ul style="margin:0;padding-left:20px;font:14px/1.5 Arial,sans-serif;color:#1e293b">{li}</ul>')
        if x["tip"]:
            p.append(lab(x["tip_title"], c))
            p.append(f'<div style="font:14px/1.5 Arial,sans-serif;color:#334155">{H.escape(x["tip"])}</div>')
        cards.append(f'<div style="background:#f8fafc;border-radius:8px;padding:16px 18px;margin:0 0 18px;'
                     f'border:1px solid #e2e8f0">{"".join(p)}</div>')
    link = (f' · <a href="https://github.com/{repo}/blob/main/SYLLABUS.md" '
            f'style="color:#2563eb">Full syllabus</a>') if repo else ""
    return (f'<div style="max-width:640px;margin:0 auto;padding:8px;background:#ffffff">'
            f'<div style="background:#0f172a;color:#ffffff;border-radius:8px;padding:16px 18px;margin:0 0 18px;'
            f'font:700 20px Arial,sans-serif">{H.escape(head)}</div>{"".join(cards)}'
            f'<div style="font:12px Arial,sans-serif;color:#64748b;padding:4px 2px">'
            f'{H.escape(footer)}{link}</div></div>')


def send_email(subject, text, html_body):
    user, pwd = os.environ.get("SMTP_USER"), os.environ.get("SMTP_PASS")
    if not (user and pwd):
        return False
    msg = EmailMessage()
    msg["Subject"], msg["From"], msg["To"] = subject, user, os.environ.get("MAIL_TO") or user
    msg.set_content(text)
    msg.add_alternative(html_body, subtype="html")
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
                out += ["", f"### {cur}: {CAL[i]:%d %b %Y} to {CAL[last]:%d %b %Y}"]
                for frm, cs in COURSES.get((t, cur), []):
                    out.append(f"Watch from {CAL[i + frm - 1]:%d %b}: [{cs['title']}]({yt(cs['query'])})")
                out += [f"Extra reading (optional): {e['resources']}", ""]
            if e["part"] == 0:
                extra = f" ({e['span']} days)" if e["span"] > 1 else ""
                probs = (" | " + "; ".join(e["problems"])) if (t == "DSA" and e["problems"]) else ""
                out.append(f"- {CAL[i]:%d %b}: {e['topic']}{extra}{probs}")
    (HERE / "SYLLABUS.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote SYLLABUS.md ({total} study days, ends {end:%a %d %b %Y})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date")
    ap.add_argument("--syllabus", action="store_true")
    ap.add_argument("--html", help="also save the email as an HTML file to preview in a browser")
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
        head = "Break day"
        secs = [sec("DSA", label="BREAK", topic="Rest day", tip_title="Note",
                    tip="No tasks today. The plan resumes on the next study day and the end date has moved.")]
    elif is_off(today):
        head, secs = f"Week {(today - WEEK1).days // 7 + 1} review", review_sections(tracks, today)
    else:
        secs = []
        for t in ORDER:
            if idx < len(tracks[t]):
                secs.append(section(t, tracks[t][idx]))
            elif t == "DSA":
                secs.append(dsa_revision(tracks, idx))
            else:
                if t in ("PYTHON", "SQL"):
                    base = tracks[t]
                    e = base[(idx - len(base)) % len(base)]
                    secs.append(sec(t, module="Revision phase", topic="Revise: " + e["topic"],
                                    items_title="Redo from memory, no old code", items=e["problems"][:2],
                                    tip_title="Then", tip=REVTIP[t]))
                else:
                    secs.append(sec(t, module="Track complete", tip_title="Use this slot", tip=TAIL[t]))
        head = f"Day {idx + 1} of {total}"
    now_ist = datetime.now(ZoneInfo("Asia/Kolkata")).date()
    footer = f"{now_ist:%A %d %b %Y} | {left} study days left"
    subject = f"{head} | {now_ist:%a %d %b}"
    text = render_text(head, secs, footer)
    page = render_html(head, secs, footer, os.environ.get("GITHUB_REPOSITORY", ""))
    print(text)
    if a.html:
        Path(a.html).write_text(f"<html><body style='background:#e2e8f0'>{page}</body></html>", encoding="utf-8")
        print(f"\n[saved HTML preview to {a.html}]")
    if send_email(subject, text, page):
        print("\n[email sent]")


if __name__ == "__main__":
    main()
