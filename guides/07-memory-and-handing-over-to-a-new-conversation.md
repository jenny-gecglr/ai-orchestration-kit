# 07. Memory and handing over to a new conversation

**What you learn:** how to give an AI team a memory that survives between conversations, and how to move a long job into a fresh conversation without losing anything or spending the large model's context on it.

[Back to the README](../README.md) · Previous: [06. Parallel work and its limits](06-parallel-work-and-its-limits.md) · Next: [08. Reading and research pipeline](08-reading-and-research-pipeline.md)

## The principle

A model remembers only what is in its current conversation. The **context window** is the amount of text it can keep in view at once. As a long job goes on, the window fills, the session becomes slower and starts to lose track of earlier details. The fix has two parts.

**Shared memory in plain files.** Decisions, rules and lessons live in plain markdown notes that every session reads first. The author calls this set of notes a "second brain". The session writes new decisions there before it closes, and a Python check reports what is missing.

**A checked handoff.** Around 80 percent full, the manager stops and hands over to a fresh conversation instead of pushing on.

## The files

| File | What is in it | Who writes it | Who reads it |
|---|---|---|---|
| Decisions file | One line per decision: date, decision, reason | The manager, every time it decides something for you | You (to review), every new session |
| Rule files | Numbered rules per kind of output | You and the manager, changed only with your yes | Every brief names one |
| Handoff note | Where the job stands right now | The closing session | The next session, first |
| Team file | Who is on the team and what each may do | You | Every session, at start |

## The handoff, step by step

1. **Notice the level.** At about 80 percent context, the manager stops starting new work.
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

3. **Let the smallest model draft the summary.** The conversation summary is reading work, so it goes to the smallest Claude model. The large model's context and cost are not spent on summarizing. The brief limits the small model to the files listed in the note.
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

## Checks

| Check | How | Pass when |
|---|---|---|
| Note complete | `handoff.py check` or your own script | No findings |
| Summary true | Manager compares it with the listed files | Every statement found in a file |
| Decisions logged | Count decisions in the note and in the decisions file | Every decision appears in both, with a reason |
| Approvals held | Read "Waiting for approval" | Nothing there was started |
| Memory updated | A check that lists notes changed in the job but not mentioned in the log | Nothing missing |

## What we do now and why

| Situation | What to do | Why |
|---|---|---|
| Context at about 80 percent | Hand over with a checked note | A crowded context makes the session slow and forgetful |
| A summary is needed | Let the smallest model draft it, then verify it | Summaries are not lasting output |
| A note lists a file | Check that it exists and is unchanged since the note | A note that points at a missing or edited file misleads the next session |
| A rule changes | Change it in every file where it is written, in the same job | An old copy of a rule keeps being followed |
| A decision is made for the user | One line in the decisions file, with a reason | The user can review and reverse it later |

## Illustrative example: a two-day report job

*Illustrative example, not a record of a real run.* Day one ends at about 80 percent context, after stage 3 of 5.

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

This is the author's own practice on long jobs: a handoff at about 80 percent context, a note with fixed sections, the summary drafted by the smallest Claude model, a script check, and a check of the summary against the source files by the main session. Every decision made on the author's behalf goes into a decisions file with its reason. The author's notes, rules and lessons live in plain markdown that every session reads first.

## Prompts you can copy

- "We are near 80 percent context. Update the handoff note from starter/handoff-note.md. Do not start new work."
- "Summarize this conversation for a handoff using only the files listed in the handoff note. Use the smallest model, then check its summary against those files."
- "Check the handoff note: sections filled, no placeholders, every listed file exists and is unchanged, every decision has a reason."
- "Start from the handoff note and the decisions file. Tell me the first unfinished gate before you do anything."
- "Show me every decision you made for me in this job, with the reasons."

## Checklist

- [ ] Decisions file exists and every decision has a reason
- [ ] Handoff note has all ten sections
- [ ] Summary drafted by the smallest model and verified
- [ ] Note checked by a script
- [ ] New conversation starts from the first unfinished gate
- [ ] Approvals stay with you
