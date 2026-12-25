# AI Orchestration Kit

<img src="assets/banner-2.jpg" alt="AI Orchestration Kit" width="770">

**Build your own AI team: one manager, cheap agents for reading, Python for measuring, and you for every decision.**

*Guide, with starter templates*

Nine guides, a copy-ready starter folder and worked examples for one way of working: Claude Code as the manager, cheaper agents for the reading, Python for anything that can be counted, and you for every decision.

**Needs:** Claude Code and Python 3 to start. The example below needs only Python; other agents are added when a job needs them.

**Tested with:** Python 3.12 on Ubuntu (GitHub Actions runs the starter self-test on every push) and on Windows 11. The shell examples are written for bash (Git Bash or WSL on Windows).

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg) ![Self-test](https://github.com/jenny-gecglr/ai-orchestration-kit/actions/workflows/selftest.yml/badge.svg)
![Manager: Claude Code](https://img.shields.io/badge/manager-Claude%20Code-blueviolet)
![Checks: Python](https://img.shields.io/badge/checks-Python-informational)
![Approvals: human only](https://img.shields.io/badge/approvals-human%20only-brightgreen)

## Try it: measure a draft with Python

In this kit, Python does the measuring. The example script checks a text file and prints PASS or FAIL lines:

```bash
git clone https://github.com/jenny-gecglr/ai-orchestration-kit
cd ai-orchestration-kit
python -I -X utf8 examples/measure_before_you_trust.py examples/sample.txt
```

```
file: examples/sample.txt
words: 157
sentences: 10
average sentence length: 15.7 words
longest sentence: 43 words
most repeated 4-gram: "looked at teams that" x2
banned phrases checked: 0, found: 0

PASS word count 157 within 50 to 1500
FAIL longest sentence 43 <= 30 words
PASS most repeated 4-gram x2 <= 2
PASS no banned phrase
RESULT: 3 passed, 1 failed
```

It exits with code 1, because one check fails on the sample. [See it in action](#see-it-in-action) shows the same script with `--banned` inside a full job.

## Build your own setup

This repository is meant to be used, not only read. Clone it, make a folder for your own work outside it, open Claude Code there, and paste the bootstrap prompt from [Guide 09](guides/09-build-your-own-setup.md) with the path of the clone filled in. Claude reads the playbook, asks which AI tools and subscriptions you already have, and creates your own files from the [starter/](starter/) folder:

| Starter file | What it becomes |
|---|---|
| [starter/CLAUDE.md.template](starter/CLAUDE.md.template) | Your project instruction file: the manager's role, delegation order, verification rules, approval list and handoff rule |
| [starter/team.md](starter/team.md) | Your own team table: each tool you have, what it reads or does, what it never does |
| [starter/agent-brief.md](starter/agent-brief.md) | The brief every sub-agent gets |
| [starter/stage-gates.md](starter/stage-gates.md) | The stages and gates of a job |
| [starter/handoff-note.md](starter/handoff-note.md) | The note that carries a job into a new conversation |
| [starter/check_numbers.py](starter/check_numbers.py) | A first Python checker you adapt to your own rules |
| [starter/rules.example.json](starter/rules.example.json) | The rules the checker reads: limits, banned and required phrases |
| [starter/recent_sessions.py](starter/recent_sessions.py) | A read-only script that lists the latest Claude Code and Codex sessions of one project folder, for when you use both |

Claude asks before installing anything and never handles your passwords. Every sign-in stays with you.

**Contents:** [Try it](#try-it-measure-a-draft-with-python) · [Build your own](#build-your-own-setup) · [See it in action](#see-it-in-action) · [What's new](#whats-new-in-v130) · [Why](#why-this-exists) · [Where the tokens are saved](#where-the-tokens-are-saved) · [The team](#the-team) · [What makes it different](#what-makes-it-different) · [How one job flows](#how-one-job-flows) · [The seven rules](#the-seven-rules) · [Which model for which stage](#which-model-for-which-stage) · [Hand over to a new conversation](#hand-over-to-a-new-conversation) · [Pitfalls and fixes](#pitfalls-and-fixes) · [Guides](#guides) · [Examples](#examples) · [Where else this fits](#where-else-this-fits) · [Docs](#docs) · [Requirements](#requirements) · [Setup check](#setup-check-on-first-run) · [Example prompts](#example-prompts) · [Example conversation](#example-conversation-illustrative) · [FAQ](#faq) · [Limitations](#limitations) · [Credits](#credits) · [License](#license)

## See it in action

One job, start to finish: you ask for a short research summary of five files.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Georgia, serif","primaryColor":"#4D1C2C","primaryTextColor":"#C7B3A3","primaryBorderColor":"#A3787B","lineColor":"#A3787B","tertiaryTextColor":"#C7B3A3","edgeLabelBackground":"#4D1C2C","secondaryColor":"#4D1C2C","tertiaryColor":"#1D0C15","clusterBkg":"#1D0C15","clusterBorder":"#A3787B","titleColor":"#C7B3A3","signalTextColor":"#9A6C70"}}}%%
sequenceDiagram
    participant User
    participant Claude
    participant Gemini
    participant Python
    User->>Claude: Summarize these five files for me
    Claude->>Claude: Split the job into stages and write one brief per agent
    Note over Gemini: At most 2 reading jobs at a time
    Claude->>Gemini: Brief A, read files 1 to 3, list findings with sources
    Claude->>Gemini: Brief B, read files 4 and 5, list findings, draft the summary
    Gemini-->>Claude: Findings A with file references
    Gemini-->>Claude: Findings B and summary draft
    Claude->>Python: Measure the draft
    Python-->>Claude: Raw numbers and PASS or FAIL lines
    Claude->>Claude: Check each finding against its source file
    Claude->>User: Summary, measurements, open questions
    User-->>Claude: Approve or ask for changes
```

**What a run looks like (illustrative).** The log is a sketch of the order of work, not a recording. Only the Python block in the middle is real: the unedited output of [examples/measure_before_you_trust.py](examples/measure_before_you_trust.py) on [examples/sample.txt](examples/sample.txt). The lines around it show the order of work.

```text
[manager]  Job split into 4 stages: read, draft, measure, verify.
[manager]  Brief A to Gemini (agy -p): files 1 to 3, findings with file references.
[manager]  Brief B to Gemini (agy -p), started 25 seconds later: files 4 and 5, findings and first summary draft.
[gemini]   Job A: findings returned, each with a file reference.
[gemini]   Job B: findings and draft returned (the sample file stands in for the draft).
[python]   python -I -X utf8 examples/measure_before_you_trust.py examples/sample.txt --banned "let's dive in" "in today's world"
file: examples/sample.txt
words: 157
sentences: 10
average sentence length: 15.7 words
longest sentence: 43 words
most repeated 4-gram: "looked at teams that" x2
banned phrases checked: 2, found: 1

PASS word count 157 within 50 to 1500
FAIL longest sentence 43 <= 30 words
PASS most repeated 4-gram x2 <= 2
FAIL banned phrase found: "let's dive in" x1
RESULT: 2 passed, 2 failed
[manager]  Round 1 of 2 did not pass. The draft goes back to the drafting agent with the two FAIL lines.
[manager]  Round 2: Python runs again on the new draft.
[manager]  Findings checked against the source files. Items with no check code stay "unverified".
[manager]  Waiting for your decision.
```

| Output | Who wrote it | Who checked it | What proved it |
|---|---|---|---|
| Summary draft | Gemini through `agy` | Python | The PASS and FAIL lines of the check script |
| Findings list | Gemini through `agy` | The manager, against the source files | Each finding matched to a passage in its file |
| Final summary | The manager, from the checked parts | You | Your yes |

## What's new in v1.3.0

- **Hand over at about 25 percent, not 80.** On a 1 million token context window, a new conversation starts at about 25 percent or when the job is finished, whichever comes first, and every job gets its own conversation. [Guide 07](guides/07-memory-and-handing-over-to-a-new-conversation.md) explains why, and how to choose a level for a smaller window.
- **A smaller model never approves a larger model's work.** Python and a separate session of the same size check it, after your yes. The same test is not run twice, and after a fix only the failed check runs again. See [Guide 03](guides/03-verification.md).
- **Fewer questions, same gates.** After your yes the next stage starts at once, and the permissions a long job can foresee needing (downloads, credits, tools) are listed and asked for once at the start. Publishing, permanent deletion, the final version, using the large model and technical jobs for Codex are still asked every time. See [Guide 05](guides/05-gates-and-human-approval.md).
- **Safer unattended work.** A long job gets a limited number of retries, and the manager never closes a program it did not start. See [Guide 06](guides/06-parallel-work-and-its-limits.md) for retries and [Guide 05](guides/05-gates-and-human-approval.md) for programs.

If you already copied the starter files, compare your `CLAUDE.md`, `team.md` and `stage-gates.md` with the new versions.

Earlier versions: see the GitHub Releases page.

## Why this exists

Most knowledge work, such as research, writing, analysis, documents, code or media, has the same shape: a lot of reading, some drafting, some checking and a few real decisions. When one large AI model does all of it, three things go wrong:

- It is **costly**, because the most expensive model ends up reading pages that a cheaper one could read just as well.
- It **hallucinates**, which means it states things that sound right but are not in the source.
- It **approves its own work**, so the same blind spot that produced a problem also misses it.

Splitting the work across many agents is not automatically better. A sub-agent is a helper model that the main session starts for one task. Multi-agent setups can use many more tokens (tokens are the units AI services count and charge for), and they can fail silently: an agent hands back output that looks plausible and is wrong, and nobody notices because nobody was assigned to check.

This playbook teaches **orchestration**: one manager model coordinating other models, scripts and a person, so that each part of a job goes to the member best suited for it. The answer it gives to both problems above:

- **Cheap agents for wide reading.** Scanning, summarizing and first-pass analysis go to the cheapest tool that can do the job.
- **Python for measuring.** Anything that can be counted or compared is checked by code, not by a model's opinion.
- **The human for decisions.** You approve, you choose, and anything that cannot be undone waits for your yes.

The author works this way. It is written down here so you can learn it and copy it. It is not a product, and it needs no special software beyond the tools you choose.

## Where the tokens are saved

No percentages here, because the saving depends on your jobs. These are the mechanisms, each one used throughout the playbook. Practical habits for each are in [docs/token-habits.md](docs/token-habits.md).

| Mechanism | What it replaces |
|---|---|
| Cheap agents do the wide reading | The large model reading every page itself |
| Python does the measuring | A model reading a draft again just to count, compare or look for a missing file |
| Gemini drafts summaries; a small model drafts handoffs | The large model spending its context on summarizing |
| The large model only touches lasting output | The large model being used for everyday drafts and checks |
| Handoffs at about 25 percent keep each context small | One endless conversation that grows slow and forgetful |
| Briefs and rule files carry the instructions | Explaining the same rules again in every message |
| Two verification rounds at most | Fix and check loops that never end |

## The team

The manager is Claude Code. Each member has one job and one thing it never does. You can swap any member for a tool you prefer: the roles matter more than the names. [Guide 01](guides/01-the-manager-and-the-team.md) explains each role in depth.

| Who | Strengths | Never does | Cost level | How it is called |
|---|---|---|---|---|
| **Claude Code** (the manager) | Splits work into stages, writes briefs, tracks gates, does the final check against the source, presents results | Decides for you; deletes, publishes or spends credits without asking | Depends on the model size of the session | The terminal session you talk to |
| **Gemini** | Reads files, images and local media files, runs every web search and deep search, reports what it sees | Checks, scores or approves anything | Low: covered by your Google plan, used for wide reading | `agy -p "task" --add-dir <folder> --print-timeout 600s` |
| **ChatGPT (images)** | Draws images and covers from a written brief and attached reference images | Checks, scores or approves anything | Covered by your ChatGPT plan | ChatGPT in Chrome, driven by Claude's browser extension |
| **ChatGPT through Codex** | Design work (for example an e-book PDF or a one-page social media posting guide), idea lists for titles or cover text, ideas or a second opinion on a written script (a text, not code), a second research pass when the Gemini result is not good enough | Reads files in bulk, summarizes or writes first drafts; reads or writes code; checks, scores or approves anything | Covered by your ChatGPT plan; in the author's plan, images and Codex draw from the same usage limit | `codex exec --skip-git-repo-check -m gpt-6.3-astra "task"` |
| **NotebookLM** | Transcripts, summaries, answering questions about long sources | Stands in for the source: its summaries are labelled as summaries | Low: covered by your Google account | MCP tools such as `notebook_list`, `notebook_get`, `notebook_query` |
| **Python** | Every measurable check: counts, lengths, durations, sizes, colours, missing files | Judges taste or visual similarity | Free, runs on your machine | Small scripts in the project, for example `python check.py draft.txt` |
| **Small Claude model** | Mechanical work, handoff summaries, sampling; takes over reading when Gemini is silent or the material is private | Lasting or creative output | Lowest of the Claude models | A sub-agent started by the manager |
| **Mid-size Claude model** | Everyday work, and checks that Python cannot do | Approves its own work or the large model's work | Medium | A sub-agent started by the manager |
| **Large Claude model** | Lasting output: a kit, a master prompt, final creative writing, repo text; a separate session checks such output | Runs without your approval; checks work it wrote itself | Highest | Only after you say yes |
| **You** | Decisions, approvals, taste, sign-ins | Nothing is decided without you | Your time, kept for the moments that need it | The chat |

Three words used a lot below:

- A **brief** is the short written order the manager gives a sub-agent: goal, rule file, inputs, output format and limits.
- A **gate** is a checkpoint between two stages: the next stage does not start until the gate passes.
- **MCP** (Model Context Protocol) is a standard way to plug an outside tool, such as NotebookLM, into Claude Code.

**Who writes code?** Claude, always. The only exception is a technical job that Claude's usage limit cannot cover: it may go to Codex, and the manager asks you every single time before it does.

More terms are explained in [docs/glossary.md](docs/glossary.md).

## What makes it different

These are the author's own rules. None of them depends on the kind of work:

- **The producer is never the checker.** Whatever a cheap agent makes is checked by someone else: Python first, then a mid-size Claude model only for what Python cannot measure.
- **Models never approve each other.** A checkmark comes only from the output of check code. An item the manager compared with its source is labelled "checked against the source", and anything else stays "unverified".
- **A smaller model never approves a larger model's work.** Work by the large model is checked by Python and by a separate session of the same size, which also needs your yes.
- **Two verification rounds at most.** After two rounds, the remaining issue goes to you as a short report instead of another loop.
- **Three minutes, then move on.** If a sub-agent gives no output within 3 minutes, the same job goes to another agent in parallel instead of waiting. Jobs that are expected to run longer, such as long media pieces, are limited by their print timeout instead.
- **Rules live in files.** Every brief names its rule file. The agent reports every change with the rule behind it, and when no rule exists it stops and asks.
- **Your words stay yours.** An agent never rewrites your own titles or texts. It may only suggest.
- **Searching goes to Gemini first.** Web searches and deep searches for sources, facts, dates, objects and photos are run by Gemini. The manager checks the addresses and writes up the result; it searches itself only when Gemini finds nothing. Search wording never contains private material.
- **ChatGPT and Codex are saved for images and design.** In the author's plan, images and Codex draw from the same usage limit, so that limit is not spent on reading files, summaries, first drafts or code. They may read a written script to give ideas or a second opinion on it. Claude writes all code, and a technical job moves to Codex only when Claude's limit is not enough and you have said yes to that job.
- **Private stays private.** Personal material is never given to Gemini or ChatGPT. It stays with Claude.
- **Long jobs move on early.** At about 25 percent of a 1 million token context window, the manager hands over to a fresh conversation through a checked note, with the summary drafted by the smallest model.
- **Memory lives in plain files.** Decisions, rules and lessons are kept in markdown notes that every new session reads first.
- **Irreversible means ask.** Deleting, publishing and spending credits always wait for your yes.

## How one job flows

Overview of the setup the starter folder builds. Only the Python checker runs as code; every other box is a rule written in your `CLAUDE.md` and starter files, which Claude Code follows.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Georgia, serif","primaryColor":"#4D1C2C","primaryTextColor":"#C7B3A3","primaryBorderColor":"#A3787B","lineColor":"#A3787B","tertiaryTextColor":"#C7B3A3","edgeLabelBackground":"#4D1C2C","secondaryColor":"#4D1C2C","tertiaryColor":"#1D0C15","clusterBkg":"#1D0C15","clusterBorder":"#A3787B","titleColor":"#C7B3A3"}}}%%
flowchart TD
    IN["Your job request and source files"]
    CFG["CLAUDE.md, team.md and rules file, built from starter/"]
    MGR["Claude Code manager splits the job into stages and tracks gates in stage-gates.md"]
    BRF["One brief per agent from agent-brief.md, naming its rule file"]
    BCK{"Brief ready? Fields filled, inputs exist, no private material for Gemini or ChatGPT"}
    GEM["Gemini via agy: wide reading, first drafts and web searches, never checks"]
    GPT["ChatGPT and Codex: images, covers, design, title ideas, script ideas, never code, never checks"]
    SML["Small Claude model: mechanical work, handoff summary, fallback reader"]
    TMO["No output after 3 minutes: same job to another agent"]
    PY{"check_numbers.py reads the text output and rules.example.json and prints PASS or FAIL"}
    ERR["Exit code 2: input problem, fix the file or the rules"]
    FIX["FAIL goes back to the producer, at most 2 rounds"]
    REP["Still open after 2 rounds: short report to you"]
    MID["Mid-size Claude checks only what Python cannot measure; a separate large session does this for large model work; otherwise unverified"]
    SRC["Manager compares the result with the source files"]
    ASK["Always ask first: spending, publishing, deletion, final version, large model, installing, a technical job to Codex"]
    YOU{"You decide: approve, change or drop"}
    OUT["Approved output: the next stage starts at once, without asking again"]
    DEC["Decisions file: one line per decision with its reason"]
    HND["handoff-note.md at about 25 percent context or when the job ends, then a new conversation"]

    IN --> MGR
    CFG --> MGR
    MGR --> BRF
    BRF --> BCK
    BCK -- "not ready" --> BRF
    BCK -- "ready" --> GEM
    BCK -- "ready" --> GPT
    BCK -- "ready" --> SML
    GEM -.-> TMO
    TMO -.-> SML
    GEM --> PY
    GPT -- "not text, or only ideas" --> MID
    SML --> PY
    PY -- "exit 2" --> ERR
    PY -- "exit 1" --> FIX
    FIX --> PY
    FIX -- "after round 2" --> REP
    PY -- "exit 0" --> MID
    MID --> SRC
    SRC --> ASK
    ASK --> YOU
    REP --> YOU
    YOU -- "change" --> MGR
    YOU -- "approve" --> OUT
    MGR -.-> DEC
    MGR -.-> HND

    classDef cBase fill:#4D1C2C,stroke:#A3787B,color:#C7B3A3,stroke-width:1.5px
    classDef cGate fill:#77732C,stroke:#C7B3A3,color:#F2E8DD,stroke-width:1.5px
    classDef cTool fill:#C7B3A3,stroke:#A3787B,color:#1D0C15,stroke-width:1.5px
    classDef cOut fill:#8F8E66,stroke:#C7B3A3,color:#1D0C15,stroke-width:1.5px
    classDef cAgent fill:#A3787B,stroke:#C7B3A3,color:#1D0C15,stroke-width:1.5px
    class IN,CFG,MGR,BRF,SRC,TMO,ERR,FIX cBase
    class GEM,GPT,SML,MID cAgent
    class PY cTool
    class BCK,ASK,YOU cGate
    class OUT,DEC,HND,REP cOut
```

In words:

1. You describe the job and what "done" means.
2. The manager splits it into stages and writes a brief for each sub-agent, using [starter/agent-brief.md](starter/agent-brief.md).
3. Gemini does the wide reading and the first drafts from it, with at most two parallel jobs at a time. The small Claude model does the mechanical work and takes over a reading job when Gemini is silent. Images and design work go to ChatGPT and Codex.
4. Python measures everything that can be measured and prints PASS or FAIL. The starter checker reads text files only, so images, design work and ideas skip it and go to step 6.
5. A check that does not pass goes back for a fix, at most twice. After that, it comes to you as a report.
6. A mid-size Claude model checks only what Python cannot measure. For work by the large model, a separate large session does this step.
7. The manager compares the result with the source files.
8. You decide: approve, change, or drop. After a yes, the next stage starts without asking again, up to the next gate that is yours.

## The seven rules

Each rule comes with the reason it exists. The guides go further, with steps and examples.

1. **Cheapest capable agent first.** Reading, scanning, summarizing, first-pass analysis and every web search go to Gemini. Mechanical work goes to the smallest Claude model, which also takes over reading when Gemini is silent or the material is private. The main session only does the final check against the source.
   *Why:* reading is the biggest part of most jobs, and it rarely needs the strongest model. Keeping the large model for judgement keeps its context clear and the cost down, and a cheap first pass is still checked later, so little is lost. ([Guide 04](guides/04-choosing-the-model-per-stage-and-controlling-cost.md))

2. **Producer is never the checker.** Someone other than the maker checks the work.
   *Why:* a model that produced a wrong statement tends to read past it again when it checks its own work. A second pair of eyes, or better a script, sees what the maker cannot. ([Guide 03](guides/03-verification.md))

3. **Python before opinion.** Everything measurable is measured by code. A mid-size model checks only what code cannot measure; work by the large model goes to a separate large session instead.
   *Why:* code gives the same answer every time and cannot be talked into a pass. The author once saw an analysis tool report sound that an audio measurement showed was not there; a number settles that kind of question at once. ([Guide 03](guides/03-verification.md))

4. **No model approves another.** Checkmarks come from check code. No code means "unverified".
   *Why:* when models approve each other, a plausible wrong answer can pass through every step. Marking an item "unverified" is honest, and it tells you exactly where your own eyes are needed. ([Guide 03](guides/03-verification.md))

5. **Two rounds, then report.** At most two verification rounds per piece of work, then the open issue goes to you.
   *Why:* loops of fix and check can run for a long time and spend many tokens without converging. After two rounds the problem usually needs a decision, not another attempt, and that decision is yours. ([Guide 05](guides/05-gates-and-human-approval.md))

6. **Briefs name their rules.** An agent works from a named rule file, cites the rule for every change, stops and asks when no rule fits, and never rewrites your own words.
   *Why:* a brief without a rule file invites the agent to invent its own taste. Citing the rule for each change makes the work easy to check, and stopping when no rule exists keeps guesses out of your work. ([Guide 02](guides/02-delegating-with-a-brief.md))

7. **You hold the keys.** Decisions and approvals are yours. Deleting, publishing, spending credits and using the largest model all ask first.
   *Why:* these steps cannot be undone or they cost real money. An agent can prepare everything up to that point, but the step itself waits for your yes. ([Guide 05](guides/05-gates-and-human-approval.md))

## Which model for which stage

| Stage of work | Who does it | Ask you first? |
|---|---|---|
| Mechanical work: renaming, moving, formatting, sampling | Small Claude model | No |
| Wide reading: scanning, first summaries, first drafts from that reading, transcripts | Gemini via `agy`, NotebookLM for long sources; the small Claude model if Gemini is silent | No, unless the material is private (then it stays with Claude) |
| Web search and deep search: sources, facts, dates, objects, photos | Gemini via `agy` | No, unless the question would reveal private material |
| Second research pass, only when the Gemini result is not good enough | ChatGPT via Codex CLI | No, unless the question would reveal private material |
| Images, covers, design work, idea lists for titles or cover text, ideas or a second opinion on a written script (a text, not code) | ChatGPT in Chrome or via Codex CLI | No, unless the material is private |
| Code | Claude, never ChatGPT or Codex | No. If Claude's usage limit is not enough and the job would go to Codex: **yes, every time** |
| Handoff summaries | Small Claude model, then checked by the main session | No |
| Everyday work, and checks Python cannot do | Mid-size Claude model | No |
| Anything measurable | Python | No |
| Lasting output: a kit, a master prompt, final creative writing, repo text | Large Claude model | **Yes, always** |
| Checking lasting output, after Python | A separate large Claude session that did not write it | **Yes, always** |
| Spending credits or money, publishing, permanent deletion, final output | You decide, the manager carries it out | **Yes, always** |

A master prompt, mentioned above, is a long instruction file that holds all the rules for one kind of output and is reused every time. When the manager wants to use the large model, it says what for and why the mid model is not enough, then waits. [Guide 04](guides/04-choosing-the-model-per-stage-and-controlling-cost.md) covers cost control in depth.

## Hand over to a new conversation

Long jobs fill the context window, which is the amount of text a model can keep in view at once. At about 25 percent of a 1 million token window, or when the job is finished, whichever comes first, the manager stops and hands over to a fresh conversation instead of pushing on. With a smaller window, choose your own level ([Guide 07](guides/07-memory-and-handing-over-to-a-new-conversation.md) explains how).

1. The current session updates one handoff note: what is done, what is half done, what waits for your approval, decisions made and why, which files changed, and what is still running in the background.
2. The smallest Claude model drafts the conversation summary, so the large model's context and cost are not spent on summarizing.
3. A script checks the note: every section present and filled, no leftover placeholders or TODO, every listed file exists and has not changed since the note was written, every decision has a reason.
4. The main session checks the small model's summary against the source files before trusting it, because cheap agents can be wrong.
5. The new conversation reads the handoff note and the decisions file first, then continues from the first unfinished gate.

If you use both Claude Code and Codex on one project, [starter/recent_sessions.py](starter/recent_sessions.py) also shows a new session what was recently discussed in the other tool, even when nobody wrote a note.

Every decision the manager makes for you is written as one line with its reason, in a decisions file you can review later. Final output, publishing, spending money or credits and permanent deletion always stay with you. Full steps: [Guide 07](guides/07-memory-and-handing-over-to-a-new-conversation.md) and [starter/handoff-note.md](starter/handoff-note.md). The note checker is published as [session-handoff-notes](https://github.com/jenny-gecglr/session-handoff-notes).

## Pitfalls and fixes

Each line is a rule the setup now follows, with the reason behind it. The full list, with the guide each rule belongs to, is in [docs/pitfalls-and-fixes.md](docs/pitfalls-and-fixes.md).

| Situation | What to do | Why |
|---|---|---|
| Several jobs on the same agent at once | Run at most 2 at a time, start them 20 to 30 seconds apart, give each its own output file | Seven jobs started together raced at sign-in and came back empty |
| One tool reports something important | Measure it with a second method before you rely on it | An analysis tool reported sound that a measurement showed was not there |
| A very large input | Cut it into pieces and send the pieces | One oversized piece timed out; smaller pieces finished |
| Generating something that must match a real object or document | Give real references (drawings, manuals, photos), never a text description alone | Text-only results drifted from the real source |
| A batch of many similar outputs | Make one trial item first and wait for approval | A full batch started before the style was settled was not what was wanted |
| One part keeps coming out weak | Leave it unused and show what you have | Regenerating without end costs time and credits without a better result |
| A tool can run more than one model | Check on every run which model actually answered | The model in use is not always the one you expect |
| Pasting through the clipboard while other sessions run | Read the clipboard back and compare before pasting | Another session can overwrite a shared clipboard |
| A job needs facts, sources or photos from the web | Send the search to Gemini first; check the addresses it returns; search yourself only if it finds nothing | The author finds Google's search better for this, the search itself runs outside the main session so only the short result comes back, and the large model should not spend its limit on hunts |
| A sub-agent goes quiet | After 3 minutes, give the same job to another agent in parallel | Waiting on a silent job blocks the whole line |
| A rule changes | Change the instruction file and its checker in the same job, then run the checker's self-test | A checker that lags behind keeps passing drafts that break the new rule |
| The conversation reaches the handoff level | Hand over at about 25 percent with a checked note | A crowded context makes the session slow and forgetful |

## Guides

The main body of the playbook. Read them in order the first time; later, jump to the one you need. Most guides have the same parts: the principle, how it works, the checks, what we do now and why, an illustrative example on a general job, evidence from the author's own work, prompts you can copy, and a short checklist.

| Guide | What you learn |
|---|---|
| [01. The manager and the team](guides/01-the-manager-and-the-team.md) | Roles, who does what, and who never checks |
| [02. Delegating with a brief](guides/02-delegating-with-a-brief.md) | How to write an agent brief with a rule source, a report format and a stop and ask rule |
| [03. Verification](guides/03-verification.md) | Python first, the producer is never the checker, no model approves another, two rounds at most |
| [04. Choosing the model per stage and controlling cost](guides/04-choosing-the-model-per-stage-and-controlling-cost.md) | Cheap agents read first, the 3 minute rule, when the large model is worth it, private data stays home |
| [05. Gates and human approval](guides/05-gates-and-human-approval.md) | Stages, gates, and what always stays with the human |
| [06. Parallel work and its limits](guides/06-parallel-work-and-its-limits.md) | Two jobs at a time, staggered starts, unique output names, cutting large inputs, timeouts |
| [07. Memory and handing over to a new conversation](guides/07-memory-and-handing-over-to-a-new-conversation.md) | Plain markdown memory, the decisions file, the 25 percent rule, a checked handoff note, using Claude Code and Codex on the same project |
| [08. Reading and research pipeline](guides/08-reading-and-research-pipeline.md) | Wide reading by cheap agents, NotebookLM summaries, reports checked against sources |
| [09. Build your own setup, step by step](guides/09-build-your-own-setup.md) | Ordered steps and a bootstrap prompt: Claude asks what you have and builds your own files from `starter/` |

## Examples

| Example | Kind | What it shows |
|---|---|---|
| [Research summary](examples/research-summary-illustrative-example.md) | Illustrative example | The full method on a five-file research summary, with the real output of the example script |
| [Document cleanup](examples/document-cleanup-illustrative-example.md) | Illustrative example | A folder of overlapping documents reduced to one clean set, with gates before anything is removed |
| [The author's production process](examples/video-production-worked-example.md) | The author's own process | One long real job shown as an example of the method, with each stage mapped to the guide that explains it |
| [3D object reference set](examples/3d-object-set-worked-example.md) | The author's own process | Building an image set of one object only from real references, with a source for every part |
| [measure_before_you_trust.py](examples/measure_before_you_trust.py) | Runnable script | Measures a text file and prints raw numbers with PASS and FAIL lines |

Try the script yourself:

```bash
git clone https://github.com/jenny-gecglr/ai-orchestration-kit.git
cd ai-orchestration-kit
python examples/measure_before_you_trust.py examples/sample.txt --banned "let's dive in" "in today's world"
```

It exits with code 1 on the sample, because the sample has two problems on purpose. Exit code 0 means every check passed, and 2 means an input problem such as a missing file. Use `--banned-file` with a JSON list of phrases for longer lists, and `--help` for the limits you can change.

## Where else this fits

The same three parts (cheap agents read widely, Python measures, you decide) can carry very different jobs. The jobs below are **ideas, not things the author has done**. Each one is worked through, with a team table and gates, in [ideas/where-else-this-fits.md](ideas/where-else-this-fits.md).

- **Research reports:** agents read the sources, Python checks that every claim has a source line, you choose the conclusions.
- **Translation checking:** agents compare source and translation, Python counts names, numbers and paragraphs on both sides, you settle the wording.
- **Product listing preparation:** agents draft listings, Python measures lengths and required fields, you approve what goes live.
- **Document cleanup:** agents find duplicates and outdated parts, Python checks links and headings, you decide what is removed.
- **Code review:** agents read the change, tests and linters do the measuring, you decide what merges.
- **Meeting and interview notes:** agents summarize, Python checks that every action item has an owner and a date, you send the final notes.

## Docs

| Page | What is in it |
|---|---|
| [docs/token-habits.md](docs/token-habits.md) | Practical habits that keep token use low, each tied to a mechanism of the method |
| [docs/pitfalls-and-fixes.md](docs/pitfalls-and-fixes.md) | Every rule the setup follows because of something observed, with the guide it belongs to |
| [docs/glossary.md](docs/glossary.md) | Plain explanations of every term used in this playbook |

## Requirements

You do not need every member to start. Claude Code and Python are enough for the starter files, the guides and the example script; add the others when a job needs them. [Guide 09](guides/09-build-your-own-setup.md) walks through the order.

| Tool | What for | Check command | How to install |
|---|---|---|---|
| Claude Code | The manager | `claude --version` | Follow Anthropic's Claude Code install guide, then sign in |
| Python 3 | Every measurable check | `python --version` | python.org, then open a new terminal |
| Gemini through `agy` | Reading files, images and media, web searches | `agy --help` | Google's Antigravity site; sign in with your Google account yourself |
| Codex CLI | ChatGPT for design work, idea lists, ideas on a written script and a second research pass | `codex --version` | OpenAI's Codex CLI (npm package `@openai/codex`), then sign in yourself |
| NotebookLM MCP (`nlm` CLI) | Transcripts, summaries, reading | `nlm --help` | A community package, not made by Google. Needs `uv` (astral.sh/uv), then `uv tool install notebooklm-mcp-cli` and `nlm login` (you sign in to Google yourself; the login session is stored on your machine) |
| yt-dlp (optional) | Downloading a low resolution copy of a video you are allowed to download | `yt-dlp --version` | Ask first; see the yt-dlp project page |
| ffmpeg (optional) | Cutting large media files into pieces, measuring audio | `ffmpeg -version` | ffmpeg.org, then add it to your PATH |
| Chrome with Claude's browser extension (optional) | Working in browser tools such as ChatGPT image drawing | Open Chrome | Chrome Web Store; sign in to each site yourself |

The author works on Windows 11. The shell examples are written for bash (Git Bash or WSL on Windows); Guide 06 also shows a PowerShell version.

## Setup check on first run

The bootstrap prompt in [Guide 09](guides/09-build-your-own-setup.md) covers the first part of the check. It tells Claude to:

1. Run only the version or help commands of Claude Code, Python, Codex, `agy` and `nlm`, and report what is present and what is missing.
2. Say what each missing tool would be for, and **ask before installing anything**.
3. Never type, ask for or store a password. Every sign-in and phone approval stays with you.

Two more checks are yours to run, or to ask Claude for:

- **Try the checker.** Run `python examples/measure_before_you_trust.py examples/sample.txt` once in the cloned repository to see that Python checks work on your machine. Exit code 1 and one FAIL line are expected on the sample.
- **Test each member.** Send one tiny job to each agent you want to use, for example `codex exec --skip-git-repo-check -m gpt-6.3-astra "Reply with one word: ready"`, and see which ones answer.

## Example prompts

- "Check my setup against the playbook and tell me which members are ready."
- "Summarize these five files. Gemini reads, at most two jobs at a time, Python measures the draft, and you check every finding against its file."
- "Write a brief for a sub-agent that compares these two reports. Use the agent brief template and name the rule file."
- "Make a stage and gate checklist for this job. Two verification rounds at most."
- "We are near 25 percent context. Write the handoff note and let the smallest model draft the summary."
- "Run starter/recent_sessions.py for this project and tell me what was discussed in the other tool. Do not take anything over."
- "Which of these checks can Python do, and which need a model? Mark the rest unverified."

## Example conversation (illustrative)

```text
You:    I have five reports. I need a one-page summary by tonight.
Claude: I will split it into four stages: read, draft, measure, verify.
        Gemini reads the first three reports in one job, and the other
        two in a second job that also writes a draft. That is the limit
        of two jobs at a time. Python measures the draft against your
        limits, and I check every finding against its report. Nothing
        goes out without your yes.
You:    Fine. Go ahead.
Claude: The first draft did not pass two checks: one sentence is far too
        long and a banned phrase was used. It went back to Gemini with
        the two FAIL lines and passed on the second round. Two findings
        are marked "unverified": I could not find them in the reports, so
        I left them out of the summary and listed them below. Do you want
        the summary as it is, or should I look for those two again?
```

## FAQ

**What kind of work is this for?** Any job with a lot of reading, some drafting and a few decisions: research, writing, analysis, documents, code, media. The author's own production process is included as one example, not as the subject.

**Do I need all of these tools?** No. Claude Code and Python are the core. Start with them and add members as jobs need them.

**Why not let one strong model do everything?** It costs more, and a model that checks its own work tends to miss its own slips. Measuring with code and splitting the roles catches slips that a self-check misses.

**Why are Gemini and ChatGPT never allowed to check?** Because the checker must be someone other than the producer, and because a checkmark must come from code. Gemini and ChatGPT are used where they are strong: Gemini for reading, drafting and searching, ChatGPT for images, design and ideas. A second opinion on a script is a suggestion for you, not a check.

**Can Codex write code when Claude's limit runs out?** Only if you say yes to that job. Claude writes all code in this setup. When its usage limit is not enough, the manager asks you, every single time, before a technical job goes to Codex.

**What happens when a check keeps failing?** After two rounds, Claude stops and tells you what is still open. You decide whether to fix it by hand, accept it, or drop that part.

**What if there is no way to measure something?** Then a mid-size Claude model looks at it, and the item is marked "unverified" in the report until you have seen it yourself.

**Can I swap Gemini or ChatGPT for other tools?** Yes. A replacement for Gemini takes the reading role: any tool that can be called from the command line and print an answer will do. A replacement for ChatGPT takes images, design and ideas. Keep the rules: neither one ever checks, scores or approves.

**Is this a Claude Code skill?** No. It is a playbook you read and adapt. Several sibling repositories turn parts of it into ready-made tools, linked from the guides.

## Limitations

- It is a way of working, not software. The only code is three small scripts: a measuring example, a first checker you adapt, and a read-only list of recent sessions.
- Some members need paid subscriptions and your own sign-in: Claude Code, ChatGPT, Gemini and NotebookLM each have their own plans and limits.
- Parallel jobs on one agent are limited. The guides use at most two at a time.
- Python cannot judge visual similarity or meaning. When two images must match, or a sentence must be true, a person or a model still has to look, and the item stays "unverified" until then.
- A passing check only proves what it measures. A draft can pass every length rule and still say something wrong, which is why the manager also compares with the source.
- The handoff check judges the form of a note. It cannot know whether "done" is really done.
- The list of recent sessions covers one computer only and relies on session file layouts that belong to Claude Code and Codex and can change.
- The model names and command options are the ones the author used. Tools change, so check them against each tool's current help.

## Credits

The visual identity of this repository (its color palette and art direction) is the author's own. The banner illustration was generated with Google Flow (Nano Banana) from original prompts, and the lettering was added afterwards. The title is set in Cinzel Decorative, the script line in Pinyon Script and the subtitle in Cormorant Garamond, all under the SIL Open Font License.

## License

MIT. See [LICENSE](LICENSE).
