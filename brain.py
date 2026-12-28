#!/usr/bin/env python3
"""Small helper for the shared brain. Needs only Python 3.

  python3 brain.py setup                          answer three questions and start
  python3 brain.py project <name>                 add a project
  python3 brain.py task <from> <to> <topic>       leave a task for another tool
  python3 brain.py inbox [name]                   show open tasks
  python3 brain.py note <project> <tool> <topic> "text"   save one line to today's log straight away
  python3 brain.py chat <project>                 print everything a normal chat needs, to paste into it
  python3 brain.py check [--all]                  safety check, runs before every commit
"""
import re
import shutil
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEAM = ROOT / "context/team.md"
ABOUT = ROOT / "context/about-me.md"
INBOX = ROOT / "inbox"

SECRETS = {
    "a private key": r"-----BEGIN [A-Z ]*PRIVATE KEY",
    "an AI service key": r"\bsk-[A-Za-z0-9_-]{20,}",
    "a GitHub token": r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,})",
    "an AWS key": r"\bAKIA[0-9A-Z]{16}\b",
    "a Google key": r"\bAIza[\w-]{35}",
    "a Slack token": r"\bxox[abprs]-[\w-]{10,}",
    "a Telegram bot token": r"\b\d{8,10}:[\w-]{35}\b",
    "a password": r"(?i)\b(?:password|passwd|api[_ -]?key|secret|token)\b\**\s*[:=]\s*[\"']?(?=\S*\d)[^\s\"'<>|]{8,}",
}


RULES = r"(AGENTS|CLAUDE)\.md|(brain|auto|upkeep)\.py|\.(githooks|cursor|claude|github)/.*"
KEEP = r"context/.*|projects/[^/]+/(status\.md|log/.*)"

CHAT = """You are helping me with the project below. These are my notes. Use them, and ask me if something is missing.
Never ask me for passwords, and don't write any in your answers.

When I say "note for my brain", answer with only this, in a box I can copy:

NOTE FOR MY BRAIN
project: {name}
date: {today}
## What was done
## Decided by me
## Still to do
"""


def secrets_in(text):
    return [what for what, pattern in SECRETS.items() if re.search(pattern, text)]


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def team():
    rows = re.findall(r"^\|\s*([a-z0-9-]+)\s*\|", TEAM.read_text(encoding="utf-8"), re.M)
    return [r for r in rows if r.strip("-")]


def git(*args):
    try:
        return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    except FileNotFoundError:
        return subprocess.CompletedProcess(args, 1, "", "Git is not installed")


def new_project(name):
    name = slug(name)
    if not name:
        sys.exit("Give the project a name with letters or numbers.")
    folder = ROOT / "projects" / name
    if folder.exists():
        sys.exit(f"projects/{name} is already there.")
    shutil.copytree(ROOT / "projects/_template", folder)
    status = folder / "status.md"
    text = status.read_text(encoding="utf-8")
    text = text.replace("<project>", name).replace("YYYY-MM-DD", str(date.today())).replace("<name>", "owner")
    status.write_text(text, encoding="utf-8")
    print(f"Added projects/{name}")


def new_task(sender, to, topic):
    names = team()
    for n in (sender, to):
        if n not in names:
            sys.exit(f"'{n}' is not in context/team.md. Names there: {', '.join(names)}")
    path = INBOX / f"{date.today()}-{sender}-to-{to}-{slug(topic)}.md"
    if path.exists():
        sys.exit(f"{path.name} is already there.")
    text = (ROOT / "templates/task.md").read_text(encoding="utf-8")
    path.write_text(text.replace("to: <name>", f"to: {to}").replace("from: <name>", f"from: {sender}"), encoding="utf-8")
    print(f"Added inbox/{path.name}. Open it and write what you need.")


def show_inbox(name=None):
    tasks = [p for p in sorted(INBOX.glob("*.md")) if p.name != "README.md" and (not name or f"-to-{name}-" in p.name)]
    print("\n".join(p.name for p in tasks) or "Nothing waiting.")


def project_folder(name):
    folder = ROOT / "projects" / slug(name)
    if not (folder / "status.md").exists():
        there = ", ".join(sorted(p.name for p in (ROOT / "projects").iterdir() if p.is_dir() and p.name != "_template"))
        sys.exit(f"There is no project called {name}. Projects: {there or 'none yet'}")
    return folder


def save_note(project, tool, topic, text):
    folder = project_folder(project)
    if tool not in team():
        sys.exit(f"'{tool}' is not in context/team.md. Names there: {', '.join(team())}")
    if secrets_in(text):
        sys.exit(f"Not saved: it looks like {secrets_in(text)[0]} is in there. Write where it is kept instead.")
    path = folder / "log" / f"{date.today()}-{tool}-{slug(topic)}.md"
    path.parent.mkdir(exist_ok=True)
    old = path.read_text(encoding="utf-8") if path.exists() else (ROOT / "templates/log.md").read_text(encoding="utf-8")
    if "## Progress" not in old:
        old = old.rstrip() + "\n\n## Progress\n"
    path.write_text(f"{old.rstrip()}\n- {datetime.now():%H:%M} {' '.join(text.split())}\n", encoding="utf-8")
    where = path.relative_to(ROOT).as_posix()
    if not (ROOT / ".git").exists():
        return print(f"Saved: {where}")
    git("add", "--", where)
    r = git("commit", "-m", f"[{tool}] {folder.name}: progress, {topic}", "--", where)
    if r.returncode:
        git("reset", "-q", "--", where)
        sys.exit(f"The line is in {where}, but Git didn't save it: {(r.stdout + r.stderr).strip()[-300:]}")
    if git("remote").stdout.strip() and git("push").returncode:
        git("pull", "--rebase", "--no-autostash")
        if git("push").returncode:
            return print(f"Saved on this computer, not on GitHub yet: {where}")
    print(f"Saved: {where}")


def for_chat(name):
    folder = project_folder(name)
    logs = sorted((folder / "log").glob("*.md"))[-1:]
    files = [ABOUT, folder / "status.md", *logs, ROOT / "context/decisions.md"]
    parts = [f"--- {p.relative_to(ROOT).as_posix()} ---\n{p.read_text(encoding='utf-8').strip()}" for p in files if p.exists()]
    text = CHAT.format(name=folder.name, today=date.today()) + "\n" + "\n\n".join(parts)
    if secrets_in(text):
        sys.exit(f"Stopped: it looks like {secrets_in(text)[0]} is in these notes. Take it out first.")
    print(text)


def ask(question, default=""):
    return input(f"{question}{f' [{default}]' if default else ''}: ").strip() or default


def setup():
    about = ABOUT.read_text(encoding="utf-8")
    if "NOT SET UP" not in about:
        sys.exit("Already set up. Edit context/about-me.md or context/team.md to change it.")
    print("Is your copy private on GitHub, or only on this computer? Your notes will be in it.")
    if ask("Type yes to carry on").lower() not in ("yes", "y"):
        sys.exit("Stopped. Nothing was changed.")
    me = ask("1. What should the tools call you?", "Owner")
    work = ask("   What do you do, in a few words?")
    rows, known = [], re.findall(r"^\|\s*([a-z0-9-]+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|$", TEAM.read_text(encoding="utf-8"), re.M)
    print("2. Which tools do you use?")
    for key, tool, best in known:
        if key.strip("-") and key != "owner" and ask(f"   {tool}? yes or no", "yes").lower() in ("yes", "y"):
            rows.append((key, tool, ask("      What is it best at?", best)))
    while (other := ask("   Another tool? Type its name, or press Enter")):
        rows.append((slug(other), other, ask("      What is it best at?", "[NOT SURE]")))
    project = ask("3. What is your first project called?", "first-project")

    about = about.replace("NOT SET UP\n\n", "").replace("- **Name:**", f"- **Name:** {me}").replace("- **What I do:**", f"- **What I do:** {work}")
    head = TEAM.read_text(encoding="utf-8").split("| claude-code")[0]
    lines = [f"| {' | '.join(c.replace('|', '/') for c in r)} |" for r in rows]
    if not (ROOT / "projects" / slug(project)).exists():
        new_project(project)
    TEAM.write_text(head + "\n".join(lines + ["| owner | Me | Decisions, money, anything public |"]) + "\n", encoding="utf-8")
    ABOUT.write_text(about, encoding="utf-8")
    if (ROOT / ".git").exists():
        git("config", "core.hooksPath", ".githooks")
    print("\nDone. Open this folder in one of your tools and say: read the brain and tell me where we are.")


def staged(kinds):
    return [n for n in git("diff", "--cached", "--name-only", "--no-renames", f"--diff-filter={kinds}", "-z").stdout.split("\0") if n]


def check(everything=""):
    if everything not in ("", "--all"):
        sys.exit(__doc__)
    problems, names = [], team()
    changed = git("ls-files", "-z").stdout.split("\0") if everything else staged("AM")
    if not everything and git("config", "brain.owner").stdout.strip() != "yes":
        for name in staged("MD"):
            if re.fullmatch(RULES, name):
                problems.append(f"{name}: this is one of the rule files. Only the owner changes them.")
        for name in staged("D"):
            if re.fullmatch(KEEP, name):
                problems.append(f"{name}: this would delete notes. Only the owner decides that.")
        if problems:
            problems.append("Did the owner say yes to exactly this, in the chat? Then save with: git -c brain.owner=yes commit")
    for name in filter(None, changed):
        text = git("show", f":{name}").stdout
        for what in secrets_in(text):
            problems.append(f"{name}: looks like {what} is in here. Take it out and write where it is kept.")
        if re.fullmatch(r"inbox/done/[^/]+\.md", name) and re.search(r"^needs owner's yes: yes\b", text, re.M):
            if not re.search(r"^owner said yes: \S", text, re.M):
                problems.append(f"{name}: this needed the owner's yes. Add 'owner said yes: <date, and their words>', or move it back to inbox/.")
        if not re.fullmatch(r"inbox/[^/]+\.md", name) or name == "inbox/README.md":
            continue
        who = "|".join(sorted(map(re.escape, names), key=len, reverse=True))
        m = re.fullmatch(rf"inbox/\d{{4}}-\d\d-\d\d-({who})-to-({who})-.+\.md", name)
        if not m:
            problems.append(f"{name}: name it YYYY-MM-DD-<from>-to-<to>-<topic>.md, with names from context/team.md.")
            continue
        for field, value in (("from", m[1]), ("to", m[2])):
            if not re.search(rf"^{field}: {re.escape(value)}\s*$", text, re.M):
                problems.append(f"{name}: the line '{field}:' must say {value}.")
        if not re.search(r"^needs owner's yes: (yes|no)\b", text, re.M):
            problems.append(f"{name}: say if it needs the owner's yes: yes or no.")
    if problems:
        print("Stopped before saving:")
        sys.exit("\n".join(f"- {p}" for p in problems))


def main():
    commands = {"setup": (setup, 0, 0), "project": (new_project, 1, 1), "task": (new_task, 3, 3), "inbox": (show_inbox, 0, 1),
                "note": (save_note, 4, 4), "chat": (for_chat, 1, 1), "check": (check, 0, 1)}
    name, args = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if name not in commands or not commands[name][1] <= len(args) <= commands[name][2]:
        sys.exit(__doc__)
    commands[name][0](*args)


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")     # Windows would stop at some letters
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        sys.exit("\nStopped.")
