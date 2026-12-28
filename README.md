# Shared brain: one memory for all your AI tools

You pay for a few AI tools, and none of them knows what the others did. So you copy and paste between them. This is a shared folder they all read and write, so one tool can carry on where another stopped.

### [▶ See how it works](https://itdsomesan.github.io/shared-brain/)

Nothing to install to look at it. It works on a phone too.

[![A bakery owner asks once, and three AI tools pass the job between them](screenshots/main.png)](https://itdsomesan.github.io/shared-brain/)

> **Real or made up?** I have used my own private version since December 2026. This is a clean copy with none of my notes in it. The bakery example is made up. In a real test, Cursor researched a website and left a task, and Claude Code found it, checked every point and sent back three corrections.

## The problem

I use Claude, ChatGPT and Cursor. Each one forgets, and none of them sees the others' work. Tools that connect them often want another subscription. This is a free folder that works with the tools you already have.

## How it works

### 1. Every tool reads the same notes first

Who you are, which tool is best at what, where each project is and what was decided.

### 2. One tool leaves a task for another

It's a short note in the `inbox` folder: what is needed, and how to know it's done. The next tool picks it up when you open it and say "check the brain's inbox".

### 3. It writes down what it did

So the next tool, or you next week, can carry on without asking again.

### 4. It keeps itself tidy

Old notes send the tools the wrong way. Once a week, the first tool you open lists the pages, dates and tasks that look out of date, checks them and tidies up. Nothing gets thrown away: old lines move to an "Old" section.

### 5. You stay in charge

The tools only bring you in when it matters: money, deleting something, going live, contacting someone or passwords. They decide the rest and write it down. If your copy is on GitHub, a check also looks for passwords before every save.

## Get your own

You need at least one AI tool that can open a folder on your computer: the Claude desktop app (its Code tab), Cursor or Codex. You don't need to know how to code.

1. **[Download it](https://github.com/itdsomesan/shared-brain/archive/refs/heads/main.zip)** and open the ZIP file. You get a folder called `shared-brain-main`. Move it somewhere you'll find it.
2. **Open that folder** in your AI tool.
3. **Say:** Set up this brain. It asks three questions and fills everything in.

That's all, and you don't need a GitHub account for it. Then open the same folder in your other tools and say: **Read the brain and tell me where we are.**

**Pass work to another tool:**

1. Say: **Leave a task for claude-code**, then what you need.
2. Open the same folder in that tool. Pick the brain folder itself, not the one around it, or the tool won't see the rules.
3. Say: **Check the brain's inbox.**

## On more than one computer (optional)

This way needs a free GitHub account. It keeps a copy online, keeps every old version, and checks for passwords before each save.

1. Press **Use this template** at the top of this page, then **Create a new repository**. Choose **Private**, because your notes will be in it.
2. Ask your AI tool: **Copy my new repository to this computer and open it.**
3. Say: **Set up this brain.**

## Let it work without you (optional)

Claude Code can pick up its tasks by itself on a Mac, if your copy came from GitHub as described above. It's off until you switch it on. Ask your tool to run `python3 auto.py on`, or `python3 auto.py off` to stop.

- **It looks every 30 minutes.** No AI runs unless a task is waiting, so looking doesn't use your allowance.
- **It can only read and write files in the brain folder.** It can't spend money, publish or contact anyone.
- **It skips tasks that need your yes,** and shows a message on your Mac if something needs you.
- **It does 6 tasks a day at most,** so two tools can't keep each other busy all night.

## Check it yourself

Open the [bakery example](example/README.md) and find these three answers:

1. **Which tool found the mistake?** Codex
2. **What was wrong?** Sunday was shown as open
3. **What is Rosie still waiting to send?** Photos of the new cakes

## What I learned

- **One page that says "now".** Long histories confuse the tools. One short status page for each project works better.
- **Notes go off.** After a week, mine still said one tool was covering for another that was already back. That's why there is a weekly tidy.
- **A tool's word isn't a yes.** Notes between tools can sound like permission, so only the owner can say yes.
- **The builder shouldn't check its own work.** A second tool finds things the first one missed.

## Words used here

| Word | Meaning |
|---|---|
| AI tool | A program like Claude Code, Cursor or Codex that can open and change files for you |
| GitHub | A website that keeps your files and every change to them |
| Repository (repo) | One project folder on GitHub |
| Template | A folder you copy to start your own |

## What it can't do

- A normal chat window, like ChatGPT on your phone, can't save to the folder by itself. You paste its note in.
- Only Claude Code on a Mac can start by itself. For the others, open the tool and tell it to check the brain's inbox.
- Your tools' own usage limits still apply.
- The rules are instructions. The tools usually follow them, but only the password and task checks can stop a save.

<details>
<summary><b>For developers</b></summary>

### Built with

Markdown, Git and three small Python files with no packages.

### Run it

```bash
python3 brain.py setup
python3 brain.py project my-website
python3 brain.py task claude-code cursor "opening hours"
python3 brain.py inbox cursor
python3 upkeep.py --now
```

The setup switches on the check. If a tool did the setup, make sure `git config core.hooksPath` says `.githooks`. Run it once on every computer, because Git doesn't copy that setting.

### Automatic start

`auto.py on` adds a Mac LaunchAgent that runs `auto.py run` every 30 minutes. Keep the brain out of Desktop, Documents and Downloads, because macOS blocks background checks there.

It starts `claude -p` with file tools only: no terminal, no connected apps. Add `--web` to let it read websites. Be careful with that, because a website it reads could try to trick it into sending your notes somewhere. The script does the Git part, puts the rule files back if a run changes them, and then stops. Its log is in `~/.shared-brain`.

### Folders

- `AGENTS.md` the rules. Codex reads it by itself, `CLAUDE.md` and `.cursor/rules/` point the other two to it
- `context/` about you, your tools and your decisions
- `projects/` one folder for each project: status and logs
- `inbox/` tasks from one tool to another
- `reports/` the weekly tidy list, made by `upkeep.py`
- `templates/` a blank task and a blank log
- `example/` the bakery. Delete it when you don't need it

### Add another tool

Add a line to `context/team.md`. If the tool doesn't read `AGENTS.md` by itself, tell it to in its own settings.

### Known limits

- The weekly tidy only spots old dates, long pages and waiting tasks. It can't tell if a sentence is true, so the tool checks before it changes anything.
- The password check knows common kinds of keys, not all of them. For a stronger one, add [gitleaks](https://github.com/gitleaks/gitleaks).
- Two tools changing the same file at the same time can clash. Git will say so.

</details>
