# My full version

The project you can download here is a clean, empty copy. This page explains the one I use every day.

Mine stays private, because it has my real notes in it. There are no names, addresses or real tasks on this page.

## What it looks like in use

I started it on 17 December 2026. Twelve days later it had more than 150 work logs and nearly 400 saves, written by six AI tools. Before that, I was the one copying messages between them.

## Who does what

The biggest change wasn't the folder. It was giving each tool one job.

| Who | Job |
|---|---|
| **Claude Code** | Plans the work, hands out tasks, looks after automations and servers |
| **Cursor** (now called Grok Build) | Builds the website and the phone assistant |
| **Codex** | Tests what the others built, and has one project of its own |
| **Hermes**, on my home server | Watches for new tasks, does first checks, tells me on Telegram |
| **Dot**, in ChatGPT | Researches |
| **Me** | Set the priorities. Money, going live and contacting people need my "go" |

The one who builds something isn't the one who tests it. That has already caught faults the builder's own tests missed.

## How a task moves

```mermaid
flowchart TD
    I[I ask for something] --> P[Claude Code plans it and writes a task]
    P --> B[Cursor builds it and writes: ready for testing]
    B --> P2[Claude Code passes it on]
    P2 --> T[Codex tests it and writes what it found]
    T -->|fault| P
    T -->|works| G{My go}
    G -->|yes| L[It goes live, and the log says how to undo it]
    G -->|no| P
```

**Tools can't give each other work freely.** There's a list of who may write to whom, and a task that breaks it is refused. Before that, several tools were sending Cursor the same instructions.

**A "go" can't be passed on.** If I say yes to one tool, another tool can't use that yes for something else.

## What each part does

| Part | In your copy | In mine |
|---|---|---|
| Rules every tool reads first | Yes | Yes, longer |
| A page for each project: where it is, what's next, what was decided | Yes | Yes |
| An inbox for tasks | Yes | Yes |
| A log after every step, saved straight away | Yes | Yes |
| A list of who has run out of usage | Yes | Yes |
| Weekly tidy up | Yes | Yes |
| Password check before every save | Common kinds, if it's on GitHub | gitleaks, which knows many more |
| Rules on who may write to whom | You can add them | Checked by a script |
| Starts small tasks by itself | Yes, if you switch it on | Yes, every 30 minutes while my Mac is awake |
| Messages on Telegram | No | Yes, from the home server |
| Shared tools, each AI with its own key | No | Yes, still being built |

## The shared tools

Some jobs need more than a folder, such as looking something up in a database. Instead of giving every AI my passwords, I put a few safe tools in n8n, and each AI gets its own key. Most of them only read. New ones start as read only.

## How it's kept safe

- **No passwords in the notes.** They say where a password is kept, never what it is. A check looks at every save, in case one slips in.
- **Private stays private.** The folder is a private GitHub repository. This public copy was made separately, so none of my notes are in its history.
- **A tool can't make itself a side door.** If a tool isn't on the list, it doesn't exist for the others.
- **Rules are not locks.** An AI can still ignore a rule. That's why the important steps wait for me, and why each key only opens what that tool needs.

## What went wrong

- **A tool ran out of usage while it was saving,** and I nearly lost its notes. Now every tool saves after each step, not at the end.
- **Old notes sent tools the wrong way.** A page that was true last week can be wrong today, so there's a weekly tidy up.
- **I got too many questions.** I had to write down which decisions are mine and which aren't.
- **The timer opened a new chat every time it ran.** Now it works quietly in the background.

## Everything it's built with

| Part | Tools |
|---|---|
| The folder | Plain text files, Git, a private GitHub repository |
| AI tools | Claude Code, Cursor, Codex, Hermes Agent, ChatGPT |
| Checks | Shell and Python scripts, gitleaks |
| Shared tools | n8n, over MCP (a way for AI tools to use other programs) |
| Messages | Telegram |
| Computers | A Mac, a home server and a small cloud server |

[Back to the project](README.md)
