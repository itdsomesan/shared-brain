#!/usr/bin/env python3
"""Weekly tidy: lists notes that look out of date in reports/upkeep.md. No AI, and it changes nothing else.

  python3 upkeep.py             make the list if the last one is a week old
  python3 upkeep.py --now       make it now
"""
import re
import sys
from datetime import date, timedelta
from pathlib import Path

OLD_PAGE, OLD_TASK, LONG_PAGE, LONG_LIST = 14, 3, 60, 25
MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
MONTH = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*"
DATE = rf"(?:(\d{{4}})-(\d\d)-(\d\d)|(\d{{1,2}}) {MONTH}(?: (\d{{4}}))?|{MONTH} (\d{{1,2}})(?:,? (\d{{4}}))?)\b"
PLAN = re.compile(rf"\b(?:until|before|by|due|planned|deadline)\b:? (?:for |on |by )?(?:(?:mon|tue|wed|thu|fri|sat|sun)[a-z]* )?{DATE}", re.I)


def day(m, today):
    y, mo, d, d2, m2, y2, m3, d3, y3 = m.groups()
    year, month, number = y or y2 or y3, mo or m2 or m3, int(d or d2 or d3)
    month = int(month) if month.isdigit() else MONTHS.index(month[:3].lower()) + 1
    found = []
    for n in [int(year)] if year else [today.year - 1, today.year, today.year + 1]:
        try:
            found.append(date(n, month, number))
        except ValueError:
            pass
    return min(found, key=lambda x: abs(x - today)) if found else None


def passed(path, root, today):
    """Lines that promise something for a day that has gone."""
    out, skip = [], False
    for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if line.startswith("#"):
            skip = bool(re.match(r"#+ (done|old)\b", line, re.I))
        if skip or line.startswith(("- [x]", "- [X]", "**Updated")):
            continue
        for m in PLAN.finditer(line):
            when = day(m, today)
            if when and when < today:
                out.append(f'{path.relative_to(root)}, line {n}: "{m[0]}" has passed')
    return out


def look(root, today):
    pages, dates, tasks = [], [], []
    for status in sorted(root.glob("projects/*/status.md")):
        if status.parent.name.startswith("_"):
            continue
        text, name = status.read_text(encoding="utf-8", errors="replace"), status.relative_to(root)
        if re.search(r"^\*\*Finished:\*\*", text, re.M):
            continue
        m = re.search(r"^\*\*Updated:\*\* (\d{4}-\d\d-\d\d)", text, re.M)
        try:
            age = (today - date.fromisoformat(m[1])).days if m else None
        except ValueError:
            age = None
        if age is None:
            pages.append(f"{name}: no date in the Updated line")
        elif age > OLD_PAGE:
            pages.append(f"{name}: last updated {age} days ago")
        if (lines := len(text.splitlines())) > LONG_PAGE:
            pages.append(f"{name}: {lines} lines, too long to read quickly")
        dates += passed(status, root, today)
        todo = status.with_name("backlog.md")
        if todo.exists():
            count = len(re.findall(r"^- \[ \]", todo.read_text(encoding="utf-8", errors="replace"), re.M))
            if count > LONG_LIST:
                pages.append(f"{todo.relative_to(root)}: {count} open items, check if all are still needed")
            dates += passed(todo, root, today)
    for task in sorted(root.glob("inbox/*.md")):
        m = re.match(r"(\d{4}-\d\d-\d\d)-", task.name)
        try:
            age = (today - date.fromisoformat(m[1])).days if m else 0
        except ValueError:
            age = 0
        if age >= OLD_TASK:
            tasks.append(f"{task.relative_to(root)}: waiting for {age} days")
    return {"Pages to check": pages, "Days that have passed": dates, "Tasks still waiting": tasks}


def main(root, now=False, today=None):
    today, out = today or date.today(), root / "reports/upkeep.md"
    if out.is_symlink() or out.parent.is_symlink():
        sys.exit("reports/upkeep.md is a link to somewhere else. Nothing was written.")
    if out.exists() and not now:
        m = re.search(r"^\*\*Made:\*\* (\d{4}-\d\d-\d\d)", out.read_text(encoding="utf-8", errors="replace"), re.M)
        if m and today - date.fromisoformat(m[1]) < timedelta(days=7):
            print("Not needed yet. The list is less than a week old.")
            return False
    found = look(root, today)
    text = f"# Weekly tidy\n\n**Made:** {today} by upkeep.py, no AI. These are hints: check each one before you change a note.\n"
    for title, items in found.items():
        text += f"\n## {title}\n\n" + ("\n".join(f"- {i}" for i in items) or "Nothing.") + "\n"
    out.parent.mkdir(exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"{sum(map(len, found.values()))} things to look at in reports/upkeep.md")
    return True


if __name__ == "__main__":
    main(Path(__file__).resolve().parent, "--now" in sys.argv[1:])
