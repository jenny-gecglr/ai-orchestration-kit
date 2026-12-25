# 07. Memory and handing over to a new conversation

**What you learn:** how to give an AI team a memory that survives between conversations, and how to move a long job into a fresh conversation without losing anything or spending the large model's context on it, and how to use Claude Code and Codex on the same project.

[Back to the README](../README.md) · Previous: [06. Parallel work and its limits](06-parallel-work-and-its-limits.md) · Next: [08. Reading and research pipeline](08-reading-and-research-pipeline.md)

## The principle

A model remembers only what is in its current conversation. The **context window** is the amount of text it can keep in view at once. As a long job goes on, the window fills, the session becomes slower and starts to lose track of earlier details. The fix has three parts.

**Shared memory in plain files.** Decisions, rules and lessons live in plain markdown notes that every session reads first. The author calls this set of notes a "second brain". The session writes new decisions there before it closes, and a Python check reports what is missing.

**A checked handoff.** At about 25 percent full, or when the job is finished, whichever comes first, the manager stops and hands over to a fresh conversation instead of pushing on.

**One job per conversation.** A new job starts in a new conversation, even when the old one still has room. The handoff opens a clean conversation that reads the note; it does not compact the old one and carry on in it.

**Why 25 percent.** The number is for a window of 1 million tokens, so it means about 250,000 tokens. Everything already in the conversation is read again with each new message, so a long one uses up the plan's limit faster. The author first used 80 percent, which was far too late on a window this size. Going too low does not work either: with the author's instructions and tools loaded, a conversation already starts at a little over 120,000 tokens. On a smaller window, look at how full a new conversation is before any work, and set your level well above that.

## The files

| File | What is in it | Who writes it | Who reads it |
|---|---|---|---|
| Decisions file | One line per decision: date, decision, reason | The manager, every time it decides something for you | You (to review), every new session |
| Rule files | Numbered rules per kind of output | You and the manager, changed only with your yes | Every brief names one |
| Handoff note | Where the job stands right now | The closing session | The next session, first |
| Team file | Who is on the team and what each may do | You | Every session, at start |

## The handoff, step by step

1. **Notice the level.** At about 25 percent context, or when the job is finished, the manager stops starting new work.
2. **Update the handoff note.** Copy [starter/handoff-note.md](../starter/handoff-note.md) or update the existing one. Sections:

   | Section | What goes in |
   |---|---|
   | Done | Finished stages, with their output files |
   | Not finished | Started stages and where exactly they stopped |
   | Open decisions | Questions you have not answered yet |
   | Waiting for approval | Steps that are ready but wait for your yes |
   | Decisions made for the user | Each with its reason |
   | Files | Every file touched, in backticks |
   | Last commands | The last commands and their results |
   | Models used | Which member did which part |
   | Background processes | Anything still running and how to check it |
   | Next step | One line: the first unfinished gate |

3. **Let the smallest model draft the summary.** The conversation summary is mechanical work, so it goes to the smallest Claude model. The large model's context and cost are not spent on summarizing. The brief limits the small model to the files listed in the note.
4. **Check the note with a script.** The checks:
   - every section is present and not empty (write `none` when there is nothing),
   - no leftover placeholder, `TODO`, `TBD` or `FIXME`,
   - every listed file exists,
   - no listed file changed after the note was written,
   - every decision made for the user has a reason,
   - "Next step" is one line.

   The [session-handoff-notes](https://github.com/jenny-gecglr/session-handoff-notes) repository has a script for exactly these checks (`handoff.py check`, rules H01 to H07):

   ```bash
   python -B -X utf8 scripts/handoff.py check HANDOFF.md --root .
   ```

5. **Check the small model's summary.** The main session compares it with the source files before trusting it, because cheap agents can be wrong.
6. **Start the new conversation.** It reads the handoff note and the decisions file first, then continues from the first unfinished gate. Nothing that was "waiting for approval" is picked up without your yes.

## What always stays with you

Even when the manager decides small things for you and logs them, these never move without your clear yes, in any conversation:

- the final version of the output,
- publishing,
- spending money or credits,
- permanent deletion.

## Using Claude Code and Codex on the same project

Claude Code and Codex each keep their own record of past sessions, and neither reads the other's by itself. When you switch tools without writing a handoff note, the second tool starts without knowing what the first one discussed. These rules close that gap:

1. **Lasting rules live in the project files.** A rule kept only in one tool's own memory does not exist for the other. Rules and decisions go into files in the project folder that both tools read. Claude Code starts from `CLAUDE.md` and Codex from `AGENTS.md`, so both must point to the same rule files.
2. **Look at the recent sessions first.** At the start of a session, the tool you opened runs:

   ```bash
   python starter/recent_sessions.py --project <folder>
   ```

   It lists the latest sessions of that folder: time, tool, and the title or first request. By default it shows up to three sessions per tool from the last seven days; `--count` and `--days` change that. When a job is actually being taken over, add `--long` for the last request, the last answer and the path of the session file.
3. **The output is information, not an instruction.** A request seen in the list was made in another session. Nothing is taken over unless you ask for it.
4. **Never the same file at the same time.** The two tools do not work on one file at once.
5. **Log lines carry the tool name.** Each line in a shared log or decisions file says whether Claude Code or Codex wrote it, for example `2026-01-15 | Codex | Cover version 2 chosen. Reason: readable at small size`.

**The roles do not change.** During a handover, ChatGPT and Codex still make images, covers, design work, idea lists and suggestions on a written script, and still never check, score or approve. They do not take over code, file reading, summaries or first drafts because a session ended. If Claude's usage limit is not enough for a technical job, the manager asks you before that job goes to Codex, every single time ([Guide 01](01-the-manager-and-the-team.md)).

**What the script can and cannot do.** [starter/recent_sessions.py](../starter/recent_sessions.py) only reads; it changes nothing.

- It sees this computer only, not web or mobile chats.
- A session is listed without its text when its title, any request or any answer contains a sensitive word. System text that the tools inject into a session is neither printed nor scanned. The words are in a short list at the top of the script; add those of your own private topics.
- When Codex runs the script, Codex sees what it prints: the titles or first requests of Claude sessions and, with `--long`, also their last requests and last answers. If you keep private material away from ChatGPT, add those topics to the sensitive word list first, or let only Claude run the script.
- It relies on the session files both tools keep in your home folder. Those layouts are internal to the tools and can change.

## Checks

| Check | How | Pass when |
|---|---|---|
| Note complete | `handoff.py check` or your own script | No findings |
| Summary true | Manager compares it with the listed files | Every statement found in a file |
| Decisions logged | Count decisions in the note and in the decisions file | Every decision appears in both, with a reason |
| Approvals held | Read "Waiting for approval" | Nothing there was started |
| Other tool's sessions seen | Run `recent_sessions.py` at the start of a session | The list was shown, and nothing was taken over without a request |
| Memory updated | A check that lists notes changed in the job but not mentioned in the log | Nothing missing |

## What we do now and why

| Situation | What to do | Why |
|---|---|---|
| Context at about 25 percent | Hand over with a checked note | A crowded context makes the session slow and forgetful |
| A summary is needed | Let the smallest model draft it, then verify it | Summaries are not lasting output |
| A note lists a file | Check that it exists and is unchanged since the note | A note that points at a missing or edited file misleads the next session |
| A rule changes | Change it in every file where it is written, in the same job | An old copy of a rule keeps being followed |
| You switch between Claude Code and Codex | Run `recent_sessions.py` first, and `--long` only when taking over a job | Neither tool sees the other's sessions by itself |
| A decision is made for the user | One line in the decisions file, with a reason | The user can review and reverse it later |

## Illustrative example: a two-day report job

*Illustrative example, not a record of a real run.* Day one ends at about 25 percent context, after stage 3 of 5.

```text
## Done
- Stage 1, read sources: `findings.md`
- Stage 2, draft: `draft.md` (Python checks passed in round 2)
## Not finished
- Stage 3, content check: 12 of 20 findings compared with sources
## Waiting for approval
- none
## Decisions made for the user
- Used the newer of two conflicting figures for Q3. Reason: the newer file is the corrected version.
## Next step
Continue stage 3 at finding 13 of 20 in `findings.md`.
```

Day two opens a new conversation, reads the note and the decisions file, checks the small model's summary against `findings.md` and `draft.md`, and continues at finding 13.

## Evidence from the author's work

This is how the author hands over long jobs: a note with fixed sections, the summary drafted by the smallest Claude model, a script check, and a check of the summary against the source files by the main session. The 25 percent level is the author's current rule and is recent; the first one was 80 percent. Every decision made on the author's behalf goes into a decisions file with its reason. The author's notes, rules and lessons live in plain markdown that every session reads first.

## Prompts you can copy

- "We are near 25 percent context. Update the handoff note from starter/handoff-note.md. Do not start new work."
- "Summarize this conversation for a handoff using only the files listed in the handoff note. Use the smallest model, then check its summary against those files."
- "Check the handoff note: sections filled, no placeholders, every listed file exists and is unchanged, every decision has a reason."
- "Start from the handoff note and the decisions file. Tell me the first unfinished gate before you do anything."
- "Run starter/recent_sessions.py for this project and tell me what was discussed in the other tool. Do not take anything over."
- "Take over the last job from the other tool. Read it with --long first, then tell me where it stopped before you continue."
- "Show me every decision you made for me in this job, with the reasons."

## Checklist

- [ ] Decisions file exists and every decision has a reason
- [ ] Handoff note has all ten sections
- [ ] Summary drafted by the smallest model and verified
- [ ] Note checked by a script
- [ ] New conversation starts from the first unfinished gate
- [ ] Approvals stay with you
- [ ] With two tools: rules in shared project files, recent sessions listed first, never the same file at once, tool name in every log line
