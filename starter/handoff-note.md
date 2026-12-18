# Handoff note: {{JOB_NAME}}

Written: {{date and time}}
Context at handoff: about {{percent}} percent

Fill in every section. Write `none` when a section has nothing in it; never leave it empty. Put every file path in backticks. Every decision needs a reason. [Guide 07](../guides/07-memory-and-handing-over-to-a-new-conversation.md) explains each section, and the [session-handoff-notes](https://github.com/jenny-gecglr/session-handoff-notes) repository has a script that checks a note like this one.

## Done
- {{finished stage, with its output file}}

## Not finished
- {{stage that was started, and where exactly it stopped}}

## Open decisions
- {{question the user has not answered yet}}

## Waiting for approval
- {{step that is ready but waits for the user's yes: spending, publishing, deleting, final output, large model}}

## Decisions made for the user
- {{decision}}. Reason: {{why}}

## Files
- `{{path}}`: {{what it is, and whether it changed in this session}}

## Last commands
- `{{command}}`: {{result in a few words}}

## Models used
- {{member}}: {{which part of the work}}

## Background processes
- {{process still running, how to check on it}}

## Next step
{{One line: the first unfinished gate and what to do there.}}

---

The new conversation starts by reading this note and the decisions file, then continues from "Next step". The summary drafted by the small model is checked against the files above before anyone relies on it.
