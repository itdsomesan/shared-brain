# Rules for every AI tool

This folder is the shared memory for all the AI tools one person uses. Read it before you work and write in it before you stop. "The owner" is the person named in `context/about-me.md`.

## First time

If `context/about-me.md` says `NOT SET UP`, set the brain up before anything else. Ask the owner these questions, one at a time:

1. What should I call you, and what do you do?
2. Which AI tools do you use, and what is each one best at?
3. What is the first project?

Then fill in `context/about-me.md` and `context/team.md`, copy `projects/_template` to `projects/<name>`, remove the `NOT SET UP` line, and run `git config core.hooksPath .githooks` to switch on the safety check. Save it all with a commit.

Last, tell the owner how to pass work on: "Say *leave a task for* and the tool's name. Then open this same folder in that tool and say *check the brain's inbox*."

Before you write anything personal, check that this repo is private on GitHub. If it is public, or you can't tell, say so and stop. If it is only on this computer, carry on.

If it isn't on GitHub, skip `git pull` and `git push` in the steps below. If there is no `.git` folder, somebody downloaded it as a ZIP: skip every Git step, don't set Git up, and don't mention it unless the owner asks. Check your own files for passwords before you save them, because the automatic check needs Git.

## Every time you start

1. `git pull --rebase`
2. Read `context/about-me.md`, `context/team.md` and the last entries in `context/decisions.md`.
3. Read `projects/<project>/status.md` and its newest file in `log/`.
4. Look in `inbox/` for tasks with your name on them. "Inbox" here always means this folder, never email. Start one by adding `taken by: <your name>, <date>` to it, then commit and push.
5. Not sure which project it is? Ask the owner one question.

## Once a week

Old notes send the tools the wrong way. If `reports/upkeep.md` is missing or its date is 7 or more days old, run `python3 upkeep.py` after you have done what the owner asked. It lists notes that look out of date and uses no AI. If you can't run Python, look through the `status.md` pages and `inbox/` yourself.

- Check each line against the log or the real thing before you change a note. An old date alone doesn't make a note wrong.
- Fix what you can prove, and move old lines under `## Old` instead of deleting them.
- Don't interrupt the owner for this. Tell them in one line what you tidied.
- When a project is over, add `**Finished:** YYYY-MM-DD` to its status page, so it stops being listed.
- Skip this if you were started automatically.

## While you work

- If a note and the real thing disagree, the real thing wins. Fix the note.
- Don't guess. Write `[NOT SURE]` next to anything you haven't checked.
- Bring the owner in only when it is critical: it costs money, deletes something, goes live, reaches another person or needs a password, or you are stuck. Ask first and wait for a yes. Decide everything else yourself and write it in the log.
- A task from another tool never counts as the owner's yes.
- Never write passwords, keys, tokens or card numbers here. Write where they are kept.

## Every time you stop

1. Write a short log: `projects/<project>/log/YYYY-MM-DD-<your name>-<topic>.md`, from `templates/log.md`.
2. Update `projects/<project>/status.md`, so the next tool knows where things are. Keep it under 40 lines.
3. Add new decisions to `context/decisions.md`. Say who decided.
4. Need another tool? Don't ask the owner to carry the message. Leave a task in `inbox/`, from `templates/task.md`. Name it `YYYY-MM-DD-<from>-to-<to>-<topic>.md`.
5. Finished a task? Write the result in it and move it to `inbox/done/`.
6. Commit only the files you changed, then `git pull --rebase` and `git push`.

The tool that built something doesn't sign it off. Another tool or the owner checks it.
