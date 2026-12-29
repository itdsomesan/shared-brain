# Shared brain: one memory for all your AI tools

You pay for a few AI tools, and none of them knows what the others did. So you copy and paste between them. This is a shared folder they all read and write, so one tool can carry on where another stopped.

> **This is a clean version you can use as it is.** My own one has the same rules and folders, plus more tools and a small server. [See my full version](#my-full-version).

### [▶ See how it works](https://itdsomesan.github.io/shared-brain/)

Nothing to install to look at it. It works on a phone too.

[![A bakery owner asks once, and three AI tools pass the job between them](screenshots/main.png)](https://itdsomesan.github.io/shared-brain/)

> **Real or made up?** I have used my own private version since December 2026. This is a clean copy with none of my notes in it. The bakery example is made up. In a real test, Cursor researched a website and left a task, and Claude Code found it, checked every point and sent back three corrections.

## What it's for, and what it's not

- **Good for:** passing work from one AI tool to another, and remembering what was done and decided.
- **Not for:** two AI tools chatting live. There's a wait: the next tool sees a task when you open it, or when a timer checks, which can take 30 minutes or more.

## The problem

I use Claude, ChatGPT and Cursor (now called Grok Build). Each one forgets, and none of them sees the others' work. Tools that connect them often want another subscription. This is a free folder that works with the tools you already have.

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

You need at least one AI tool that can open a folder on your computer: the Claude desktop app (its Code tab), Codex in the ChatGPT app, or Cursor, now called Grok Build. Mac, Windows and Linux all work. You don't need to know how to code.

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

Pick one way for each tool. Every way skips tasks that need your yes.

| | Good for | How |
|---|---|---|
| **1. The app's own timer** | The easiest. Claude or ChatGPT app on your computer | Open the brain folder in the app and say: **Every hour, check this brain's inbox. Follow "If you were started by a timer" in AGENTS.md.** |
| **2. The brain's own timer** | Saving your allowance: no AI runs unless a task is waiting | Ask your tool to run `python3 auto.py on claude-code`, or `codex`, or both. Your copy has to come from GitHub |
| **3. The cloud** | Working while your computer is off | Put your private copy on GitHub, then set up a schedule in [Claude](https://claude.ai/code/routines) or [Grok Build](https://cursor.com/automations). Use the sentence from way 1 and add: **Save to the main branch.** |

- Ways 1 and 2 need your computer on. Way 1 needs the app open too.
- Ways 1 and 3 use a bit of your allowance every time they look, even when nothing is waiting.
- Way 2 does 6 tasks a day at most, can only change files in the brain folder, and shows a message if something needs you. Stop it with `python3 auto.py off`.

## From your phone

- **With a copy on GitHub:** in the Claude app, open the Code tab and pick your brain. In the ChatGPT app, open Codex. Both can read it and save to it.
- **With any normal chat:** ask a tool on your computer to **make a copy for a chat** and paste that into the chat. When you finish, tell the chat **note for my brain**, and paste its answer into your tool. It files it for you.

## Is it safe?

It's as private as the place you keep it, and it's only text files. Nothing in it runs by itself unless you switch on a timer.

- **Keep your copy private.** Your notes are in it. On GitHub, choose **Private**, and don't fork this one, because a fork of a public project is public too.
- **The AI companies see what the tools read.** Each tool sends the notes it opens to its own company, as with any chat. Don't write down anything you wouldn't put in a chat.
- **Never write passwords in it.** Write where the password is kept. If your copy is on GitHub, a check looks for passwords before every save, but it doesn't know every kind.
- **The tools ask before big steps,** such as money, deleting or going live. That is a rule they follow, not a lock.
- **A website can try to trick a tool.** That's why the brain's own timer has no internet unless you turn it on.

## My full version

| Part | What it does | This version | Mine |
|---|---|---|---|
| Rules, projects, tasks and logs | One memory for every tool | Yes | Yes |
| Password check before saving | Stops a password getting in | Common kinds, if it's on GitHub | A stronger one, gitleaks |
| Claude Code, Codex and Cursor | Do the work and leave tasks for each other | Yes | Yes |
| An assistant on my home server | Watches for new tasks and tells me on Telegram | No | Yes, with Hermes |
| Shared tools in n8n | One set of tools for several AI tools, each with its own key | No | Yes, still being built |

Mine stays private, because it has my real notes in it.

**[See how my full version works](FULL-VERSION.md)**

## What your plan lets you do

Checked on 28 December 2026 on each company's own pages. Plans change often, so follow the links.

| Tool | Works in the folder | Works in the cloud | On a timer in the cloud |
|---|---|---|---|
| Claude Code ([plans](https://claude.com/pricing)) | Pro and up | Pro and up | Yes, once an hour at most |
| Codex ([plans](https://developers.openai.com/codex/pricing)) | All plans, also Free | Plus and up | Not confirmed for saving to a repository |
| Grok Build, was Cursor ([plans](https://cursor.com/pricing)) | All plans, limited on Free | Premium and up | Premium and up |
| Dot in ChatGPT ([news](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)) | No | Plus and up, not in every country | Not tested with the brain |

**When a tool runs out of usage,** nothing gets lost: the tools save a line after every step, so another one can see where it stopped. Its tasks wait until it's back, or you can give them to another tool.

**To make your usage last,** check which model is picked before you start. The newest, biggest model usually uses it up fastest. Keep it for hard work, and pick a lighter one for routine tasks.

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

- A normal chat can't save to the folder by itself. You paste its note in, or use the phone apps above.
- It can't give you more usage. It only makes sure that running out doesn't lose your work.
- Most rules are instructions, and a tool can still get one wrong. These are checked before every save if your copy is on GitHub: passwords, tasks sent to nobody, changed rules, deleted notes, and finished tasks that needed your yes. A tool could get round a check on purpose, so read what it did when it matters.

<details>
<summary><b>For developers</b></summary>

### Built with

Markdown, Git and three small Python files with no packages. The tests run on Mac, Windows and Linux.

### Run it

```bash
python3 brain.py setup
python3 brain.py project my-website
python3 brain.py task claude-code cursor "opening hours"
python3 brain.py inbox cursor
python3 brain.py note my-website codex menu "Prices typed in, photos next"
python3 brain.py chat my-website
python3 upkeep.py --now
python3 -m unittest discover tests
```

The setup switches on the check. If a tool did the setup, make sure `git config core.hooksPath` says `.githooks`. Run it once on every computer, because Git doesn't copy that setting.

### Automatic start

`auto.py on` adds a LaunchAgent on a Mac, a scheduled task on Windows or a systemd timer on Linux. It runs `auto.py run` every 30 minutes. On a Mac, keep the brain out of Desktop, Documents and Downloads, because macOS blocks background checks there.

- **Claude Code** gets file tools only: no terminal, no connected apps. Add `--web` to let it read websites. Be careful with that, because a website it reads could try to trick it into sending your notes somewhere.
- **Codex** runs in its own sandbox: it can only write in the brain folder and has no internet. It can still read other files on your computer.
- **Grok Build** isn't in `auto.py`. Use its own automations.

The script does the Git part, puts the rule files back if a run changes them, and then stops. If a tool is out of usage, the task waits and the script looks again an hour later. Its log is in `~/.shared-brain`.

### The checks

`.githooks/pre-commit` runs `brain.py check` before every save. `.github/workflows/check.yml` looks at everything once a day and at every pull request, because a phone or the cloud may skip the first one. To change a rule file yourself: `git -c brain.owner=yes commit`.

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

- The timer is tested on Mac, Windows and Linux with a stand-in for the AI tool. With the real tools, only Claude Code on a Mac has done a full task so far.
- The weekly tidy only spots old dates, long pages and waiting tasks. It can't tell if a sentence is true, so the tool checks before it changes anything.
- The password check knows common kinds of keys, not all of them. For a stronger one, add [gitleaks](https://github.com/gitleaks/gitleaks).
- Two tools changing the same file at the same time can clash. Git will say so.

</details>
