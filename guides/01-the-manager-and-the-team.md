# 01. The manager and the team

**What you learn:** what orchestration means, which roles a small AI team needs, what each member is allowed to do, and why some members never check anything.

[Back to the README](../README.md) · Next: [02. Delegating with a brief](02-delegating-with-a-brief.md)

## The principle

Orchestration means one manager splitting a job into parts and handing each part to the member best suited for it. The manager does not do all the work. It plans, writes the orders, keeps track of what has passed and what has not, and does the last comparison with the source before anything reaches you.

Every member gets two things in writing: **what it does** and **what it never does**. The second line matters more. A team where every member may also check and approve is a team where nobody is really checking.

## The roles

| Role | Who plays it in the author's setup | What it does | What it never does |
|---|---|---|---|
| Manager | Claude Code, the session you talk to | Splits the job into stages, writes briefs, tracks gates, compares results with the source, presents them | Decides for you; deletes, publishes or spends credits without asking |
| Wide reader | Gemini through `agy` | Reads many files quickly, runs every web search and deep search, makes first summaries and first drafts | Checks, scores or approves anything |
| Long source reader | NotebookLM through MCP | Transcripts, summaries of long documents, answers about a source | Stands in for the source; its summaries are labelled as summaries |
| Drawer and designer | ChatGPT in Chrome, and ChatGPT through the Codex CLI | Images and covers from a brief and reference images, design work, idea lists for titles or cover text, ideas or a second opinion on a written script (a text, not code), a second research pass when the Gemini result is not good enough | Reads files in bulk, summarizes or writes first drafts; reads or writes code; checks, scores or approves anything |
| Mechanic | The smallest Claude model | Renaming, moving, formatting, sampling, handoff summaries; takes over a reading job when Gemini is silent or the material is private | Lasting or creative output |
| Everyday worker and checker | A mid-size Claude model | Normal work, code included, and the checks that code cannot do | Approves its own work or the large model's work |
| Specialist | The largest Claude model | Lasting output: a kit, a master prompt, final creative writing, repository text; a separate session checks such output | Runs without your yes; checks work it wrote itself |
| Measurer | Python | Counts, lengths, durations, sizes, colours, missing files | Judges meaning, taste or visual similarity |
| Owner | You | Decisions, approvals, taste, sign-ins | Nothing is decided without you |

A **sub-agent** is any member the manager starts for one task: a smaller Claude model, or another tool called from the command line.

## Why some members never check

Three reasons, each one a rule of this playbook:

1. **The producer is never the checker.** A member that wrote something reads past its own slips. So the reader that drafted a summary is not the one that checks it.
2. **A checkmark comes from code.** If something can be measured, Python measures it. A model's "looks good" is not a checkmark.
3. **Models never approve each other.** When one model approves another, a plausible wrong answer can pass every step. If there is no check code for an item, it is marked "unverified" and shown to you.

Gemini and ChatGPT are therefore used for what they are good at, and never for checking, scoring or approving. Gemini reads, watches, searches and drafts. ChatGPT draws, designs and gives ideas. The author's rule for Gemini is short: it watches and reports what it sees.

## What ChatGPT and Codex are for

In the author's plan, images and Codex draw from the same usage limit. Every reading job sent to Codex would leave less for images, so the limit is saved for the work this member is kept for:

| Work | Example |
|---|---|
| Images and covers | A cover drawn from a brief and reference images |
| Design work | An e-book PDF, a one-page social media posting guide |
| Idea lists | Ten options for a title or for the text on a cover |
| Ideas on a written script | Reads the script of a video, a text and not code, and gives ideas or a second opinion |
| A second research pass | Only when the Gemini result is not good enough |

Reading files, scanning, summaries and first drafts are not on this list. They go to Gemini through `agy`.

Two limits apply:

- **No checking, without exception.** ChatGPT and Codex never check, score or approve. A second opinion on a script is a suggestion for you, not a checkmark.
- **No code, with one exception.** They do not read or write code. Claude writes all code.

The exception: when Claude's usage limit is not enough, a technical job may go to Codex, and the manager asks you every single time before it does. A yes for one job does not cover the next one.

## How it works

1. **Write your team down.** Copy [starter/team.md](../starter/team.md) and fill in one row per tool you actually have. Write the exact command for each, so the manager never guesses.
2. **Write the "never does" column first.** For every member except Python and you, it starts with "check, score or approve".
3. **Mark what may see private material.** In the author's setup, private or personal material never goes to Gemini or ChatGPT. It stays with Claude.
4. **Put the team file in the manager's start-up reading.** [starter/CLAUDE.md.template](../starter/CLAUDE.md.template) lists it as one of the three files every session reads first.
5. **Test each member once.** Send each one a tiny job and check it answers. The author tested the Codex CLI with a one-word reply:

   ```bash
   codex exec --skip-git-repo-check -m gpt-6.3-astra "Reply with one word: ready"
   ```

   For Gemini through `agy`, the call shape is:

   ```bash
   agy -p "List the file names in this folder and nothing else." --add-dir ./inputs --print-timeout 600s
   ```

## Checks

| Check | How | Pass when |
|---|---|---|
| Every member has a "never does" line | Read `team.md` | No empty cell in that column |
| No reader or drawer is allowed to check | Read `team.md` | "Check, score or approve" is in their "never does" cell |
| Every member answers | One tiny test job each | Each prints an answer |
| Private material has a home | Read `team.md` | Only Claude has "yes" in the private column |

## What we do now and why

| Situation | What to do | Why |
|---|---|---|
| A reader offers a verdict ("this is correct") | Treat it as a claim and send it to Python or the manager | A reader is never the checker |
| Two models agree | Still measure what can be measured | Agreement between models is not proof |
| A tool can run more than one model | Check on every run which model actually answered | The model in use is not always the one you expect |
| Claude's usage limit is not enough for a technical job | Ask the owner before giving it to Codex, every time | Claude writes all code; the exception belongs to the owner |
| A job touches personal material | Keep it with Claude | Private material does not leave the main session |

## Illustrative example: a small report team

*Illustrative example, not a record of a real run.* You need a two-page report from twenty meeting notes.

| Stage | Member | Output |
|---|---|---|
| Read notes 1 to 10 | Gemini, job A | `findings-a.md`, each finding with its note name |
| Read notes 11 to 20 | Gemini, job B | `findings-b.md`, same format |
| Merge and sort findings | Small Claude model | `findings.md` |
| Count findings without a source | Python | PASS or FAIL line |
| Draft the report | Mid-size Claude model | `draft.md` |
| Measure length, sentence length, banned phrases | Python | PASS or FAIL lines |
| Compare draft with the notes | Manager | `check-report.md` |
| Approve | You | Your yes |

Nobody in this table checks their own output.

## Evidence from the author's work

The author learned the "never trust one tool" part of this while producing media: an analysis tool once reported music and sound effects in a file, and an audio measurement showed there were none. Since then, a reader's claim about anything that matters is measured a second way before it is used.

## Prompts you can copy

- "Read starter/team.md and tell me which roles I have not filled yet."
- "For each member in my team file, run one tiny test job and report which ones answered."
- "Rewrite my team table so that every member except Python and me has 'check, score or approve' in its never-does column."
- "Give ChatGPT a brief for ten title ideas. It only suggests; I choose."
- "Which of my tools are allowed to see private material? Show me the rows and ask me to confirm."

## Checklist

- [ ] `team.md` filled in with only the tools I have
- [ ] Every member has a "never does" line
- [ ] Readers and drawers never check
- [ ] ChatGPT and Codex never read or write code, unless I said yes to that one job
- [ ] Private material stays with Claude
- [ ] Every member answered a test job
