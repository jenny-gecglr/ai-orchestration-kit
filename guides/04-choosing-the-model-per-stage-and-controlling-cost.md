# 04. Choosing the model per stage and controlling cost

**What you learn:** which member gets which kind of work, when the large model is worth it, how to keep waiting and token use down, and why private material never leaves the main session.

[Back to the README](../README.md) · Previous: [03. Verification](03-verification.md) · Next: [05. Gates and human approval](05-gates-and-human-approval.md)

## The principle

Every stage of a job gets the cheapest member that can do it well. The main session, which is usually the most expensive context you have, keeps its attention for planning, the final check against the source, and talking to you.

Five habits carry this:

1. **Cheap agents read first.** Reading, scanning, summarizing and first-pass analysis go to Gemini through `agy -p`. The smallest Claude model takes the mechanical work, and takes over reading when Gemini is silent or the material is private.
2. **The 3 minute rule.** For ordinary jobs (long media pieces are limited by their print timeout instead), if a sub-agent gives no output within 3 minutes, the manager does not wait. It gives the same job to another agent in parallel.
3. **The large model only for lasting output.** A kit, a master prompt, final creative writing or repository text: work you will keep and reuse. Everything else is small or mid-size.
4. **Ask before the large model.** The manager says what it wants the large model for, and waits for your yes.
5. **Searching goes to Gemini first.** Every web search, including deep searches for sources, facts, dates, objects and photos, is run by Gemini through `agy -p`. The author's reasons: Google's search works better for this, and the search itself runs outside the main session, so only the short result comes back. The manager only starts the search, opens the addresses it returns to check them briefly, and writes up the result. Its own web search is used only when Gemini finds nothing. The large model is never given the job of hunting for sources or photos. Search wording never contains private material.

ChatGPT and Codex are not on the reading list: files, scanning, summaries and first drafts are never given to them. In the author's plan, images and Codex draw from the same usage limit, so it is saved for images, covers, design work, idea lists and ideas or a second opinion on a written script (a text, not code), plus a second research pass when the Gemini result is not good enough. They never read or write code: Claude writes all code. Only when Claude's usage limit is not enough may a technical job go to Codex, and the manager asks you every single time before it does.

And one boundary that is not about cost: **private material never leaves.** Personal material is never given to Gemini or ChatGPT. It stays with Claude.

## Model by stage

| Stage | Member | Ask first? | Typical brief |
|---|---|---|---|
| Mechanical: rename, move, format, sample, merge lists | Small Claude model | No | "Merge these two lists, keep the file references" |
| Wide reading, first summaries and first drafts from that reading | Gemini, NotebookLM for long sources | No, unless private | "Read these files, list findings with references" |
| Web search and deep search: sources, facts, dates, objects, photos | Gemini through `agy` | No, unless the question would reveal private material | "Find the original source of this claim and give the address of each page" |
| Second research pass, only when the Gemini result is not good enough | ChatGPT via `codex exec` | No, unless the question would reveal private material | "Answer this question again from the web and give the address of each page" |
| Images, covers, design work, idea lists, ideas or a second opinion on a written script (a text, not code) | ChatGPT in Chrome or via `codex exec` | No, unless private | "Give ten ideas for this title, one line each" |
| Code | Claude, never ChatGPT or Codex | No; **yes, every time**, if it would go to Codex | "Write the check script for these five rules" |
| Handoff and conversation summaries | Small Claude model | No | "Summarize using only the files listed in the note" |
| Measuring | Python | No | `python starter/check_numbers.py ...` |
| Everyday drafting and checks Python cannot do | Mid-size Claude model | No | "Check each finding against its source, quote the passage" |
| Lasting output | Large Claude model | **Yes** | "Write the final master prompt from these approved rules" |
| Checking lasting output, after Python | A separate large Claude session that did not write it | **Yes** | "Check this rule file against the approved rules list, quote the rule for each finding" |
| Spending credits or money | You decide, the manager carries out | **Yes** | |

## How it works

1. **Label each stage of the job.** In [starter/stage-gates.md](../starter/stage-gates.md), write next to each stage whether it is mechanical, reading, everyday, measuring or lasting.
2. **Assign the member from the table above.** When in doubt, start one size smaller. A check later catches a weak first pass; a large model on every stage has no such safety net for your budget.
3. **Check for private material.** If any input is private, that stage stays with Claude, whatever its size.
4. **Start the reading jobs.** At most two at a time on the same agent ([Guide 06](06-parallel-work-and-its-limits.md)).
5. **Watch the clock.** No output after 3 minutes: start the same brief on another agent. For reading, a silent Gemini job goes to the smallest Claude model. Keep whichever answer arrives first and passes the checks.
6. **Measure with Python, not with a model.** Asking a model to re-read a draft to count words costs tokens and can be wrong. A script costs nothing and is exact.
7. **Ask before the large model.** The request names the output, why it is lasting, and why the mid-size model is not enough.

## How a large model request looks (illustrative)

```text
I would like to use the large model for one task:
  Output:   the final version of the rule file for weekly reports
  Why:      it will be reused for every report from now on
  Why not the mid model: the rules must be consistent across 40 cases
  Input:    the approved rules list, nothing else
May I go ahead?
```

## Checks

| Check | How | Pass when |
|---|---|---|
| Every stage has a member | Read the stage sheet | No empty cell |
| Large model only on lasting output | Read the stage sheet | Every large model row is marked lasting and approved |
| No private input to an outside agent | Compare inputs with the private list | No match |
| Web searches ran through Gemini first | Look at the job list | Every search has a Gemini job, or a note that Gemini found nothing |
| No silent job blocks the line | Look at start times | No job without output for more than 3 minutes without a parallel replacement |

## What we do now and why

| Situation | What to do | Why |
|---|---|---|
| A reading job is silent | After 3 minutes, start the same job on another agent | Waiting on a silent job blocks every stage after it |
| Claude's usage limit is not enough for a technical job | Ask the user before giving it to Codex, every time | Codex does not touch code without a yes for that job |
| A model is asked to count or compare | Use Python instead | Exact, repeatable and free |
| The large model is the default in a session | Move routine stages to smaller sub-agents | The large model's context is the most expensive place to read in |
| A summary of the conversation is needed | Let the smallest model draft it and check it against the files | A handoff summary is mechanical work, not lasting output |
| Personal material is part of the job | Keep that stage with Claude | Private material is never given to Gemini or ChatGPT |
| A tool can run more than one model | Confirm which model answered | The model in use is not always the one you expect |

## Illustrative example: code review on a budget

*Illustrative example, not a record of a real run.* A pull request touches 30 files.

| Stage | Member | Why this size |
|---|---|---|
| Summarize what each file change does | Gemini, two jobs: files 1 to 15 and files 16 to 30 | Wide reading |
| Run tests and the linter | Python and the project's own tools | Measurable |
| Merge the summaries into one list | Small Claude model | Mechanical |
| Check the risky changes the tests do not cover | Mid-size Claude model | Judgement, not lasting |
| Decide what merges | You | Decision |

The large model is not used at all: nothing here is lasting output.

## Evidence from the author's work

In the author's setup, web searches go to Gemini first, and reading, scanning and first-pass analysis go to Gemini via `agy -p`, with the smallest Claude model as the fallback, and the main session only does the final check against the source. A sub-agent that is silent for 3 minutes is replaced by another agent in parallel. The largest model is used only for lasting output, and only after approval. Paid, credit-based tools are not spent on work a cheaper member can do; for example, the author gets transcripts from Gemini and NotebookLM instead ([Guide 08](08-reading-and-research-pipeline.md)).

## Prompts you can copy

- "Label every stage of this job as mechanical, reading, everyday, measuring or lasting, and assign the cheapest member that can do it."
- "Which stages would you give to the large model? For each, tell me why it is lasting and why the mid model is not enough. Wait for my yes."
- "If any agent is silent for 3 minutes, start the same brief on another agent and keep the first answer that passes the checks."
- "Do not ask a model to count. Write the Python check."
- "Check the inputs of every stage against my private list before anything is sent out."

## Checklist

- [ ] Every stage labelled and assigned
- [ ] Reading goes to Gemini first
- [ ] Python measures; models do not count
- [ ] The 3 minute rule is in the manager's instructions
- [ ] Large model only for lasting output, after a yes
- [ ] ChatGPT and Codex kept for images, design and ideas; no file reading, summaries or first drafts; no code without a yes for that job
- [ ] Private material stays with Claude
