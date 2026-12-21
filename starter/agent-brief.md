# Agent brief

Copy this block for every job you hand to a sub-agent. Fill in every field; write `none` where nothing applies. A brief with an empty field is not ready to send. [Guide 02](../guides/02-delegating-with-a-brief.md) explains each field.

```text
BRIEF: {{short job name}}
Agent: {{which member, for example Gemini via agy, small Claude model, ChatGPT via codex exec for design or ideas}}
Started: {{date and time}}        Output file: {{unique file name for this job}}

1. GOAL
   {{One or two sentences: what must exist when you are done.}}

2. RULE SOURCE
   Follow the rules in: {{path to the rule file}}
   If two rules conflict, the rule file wins over this brief.

3. ALLOWED INPUTS
   You may read only:
   - {{file or folder}}
   - {{file or folder}}
   Do not search the web or other folders unless listed here. For a search brief, list `web` here and ask for the address of every page used.

4. OUTPUT FORMAT
   {{Exact shape: a markdown table with columns ..., a list, a draft of at most N words, ...}}
   Write the output to: {{output file}}

5. YOU MUST NOT
   - Approve, score or mark anything as checked. You only report.
   - Change the user's own titles or texts. You may suggest, with a reason.
   - Invent facts, sources or numbers. If something is not in the inputs, write "not in the sources".
   - Delete, publish, send or spend anything.
   - {{any job specific limit}}

6. REPORT FORMAT
   For every change or claim, give:
   - what: {{the change or the claim}} | where: {{file and line, or section}} | rule: {{the rule from the rule file behind it, by number or quote}}
   One line per change or claim.
   End with a list of anything you could not do, and why.

7. STOP AND ASK
   If no rule in the rule file covers a decision you need to make,
   stop, write the question at the top of the output file, and do not guess.

8. TIME
   If you cannot produce output, say so at once. The manager will give
   the job to another agent after 3 minutes without output.
```

## Before you send it, the manager checks

| Check | Pass when |
|---|---|
| Every field filled | No `{{` left, empty fields say `none` |
| Rule file exists | The path in section 2 opens |
| Inputs exist | Every path in section 3 opens |
| Output name is unique | No other running job writes to the same file |
| No private material | Nothing in section 3 is on the private list, unless the agent is Claude |
