# 09. Build your own setup, step by step

**What you learn:** how to turn this repository into your own working setup: your own instruction file, team table, brief, gates and first checker, and a first small job run the playbook's way.

[Back to the README](../README.md) · Previous: [08. Reading and research pipeline](08-reading-and-research-pipeline.md)

## What you need before you start

| Needed | Why | Check |
|---|---|---|
| Claude Code, signed in | The manager | `claude --version` |
| Python 3 | The checks | `python --version` |
| Git, or a downloaded copy of this repository | The starter files | `git --version` |
| Any other AI tools you already pay for or use | Extra members, for example Gemini for reading, ChatGPT for images and design | Claude will ask you |

You do not need Gemini, ChatGPT or NotebookLM to start. With Claude Code and Python alone, the smallest Claude model takes the reading role. Add the others later.

## The steps

### Step 1. Get the repository

```bash
git clone https://github.com/jenny-gecglr/ai-orchestration-kit.git
cd ai-orchestration-kit
```

### Step 2. Try the checker once

```bash
python examples/measure_before_you_trust.py examples/sample.txt --banned "let's dive in"
python starter/check_numbers.py --selftest
```

The first prints raw numbers and PASS or FAIL lines on a sample that has two problems on purpose. The second ends with `SELFTEST OK 6/6`. Now you have seen Python do the measuring.

### Step 3. Make a project folder

Create a folder for your own work, outside this repository, and open Claude Code there. Keep the path of this repository at hand; Claude needs to read it.

### Step 4. Paste the bootstrap prompt

Copy the whole block below into Claude Code. Replace `<path to the playbook>` with the folder you cloned in step 1.

```text
BOOTSTRAP: build my own AI team setup from the playbook.

1. Read <path to the playbook>/README.md, every file in guides/, and every
   file in starter/. Do not change anything in that folder.

2. Ask me, one short group of questions at a time:
   - which AI tools and subscriptions I already have (for example Claude
     plan, ChatGPT, Gemini, NotebookLM, others), and which of them I am
     signed in to on this computer;
   - what kind of work I want this setup for, and one small first job;
   - what counts as private material for me;
   - which steps must always wait for my yes (start from: spending money
     or credits, publishing or sending, permanent deletion, final output,
     using the largest model).

3. Check which tools are installed by running only their version or help
   commands (claude --version, python --version, codex --version,
   agy --help, nlm --help). Report what is present and what is missing.
   Do NOT install anything. For each missing tool, tell me what it would
   be for and ask me first. Never type, ask for or store a password; every
   sign-in and phone approval stays with me.

4. In my current project folder, create:
   - CLAUDE.md from starter/CLAUDE.md.template, with every {{PLACEHOLDER}}
     filled from my answers, lines for tools I do not have removed, and
     the handoff level in section 9 set for the size of my context window;
   - team.md from starter/team.md, only with tools I have;
   - briefs/agent-brief.md from starter/agent-brief.md;
   - stage-gates.md from starter/stage-gates.md;
   - handoff-note.md from starter/handoff-note.md, left unfilled;
   - checks/recent_sessions.py copied from starter/, only if I use both
     Claude Code and Codex on this project;
   - AGENTS.md, only if I use both tools: Codex starts from this file, so
     it must point to the same rule files as CLAUDE.md;
   - decisions.md, empty except for a header line;
   - checks/check_numbers.py copied from starter/, and
     checks/rules.json with rules that fit my first job.
   Show me the list of files before you write them, and wait for my yes.

5. Run a Python check on the files you created: no {{ left in CLAUDE.md
   or team.md, every file in the list exists, the checker's --selftest
   passes. Show me the raw output.

6. Propose the first small job: its stages, one gate per stage, who does
   each stage and who checks it. Wait for my yes. Then write
   the plan into stage-gates.md and tell me to open a new conversation
   in this folder for it.
```

What to expect: Claude asks you questions, tells you which tools it found, lists the files it wants to create and waits for your yes. Nothing is installed and no password is typed.

### Step 5. Read your CLAUDE.md

Open the new `CLAUDE.md` and read it once. Check three things:

- The delegation table lists only tools you have.
- The "Always ask first" list matches what you said.
- The private material list is right.

Change anything that is wrong yourself, or ask Claude to change it.

### Step 6. Run the first small job

Open a new conversation in your project folder. It reads the new `CLAUDE.md` from the start, and it follows the rule of one job per conversation ([Guide 07](07-memory-and-handing-over-to-a-new-conversation.md)).

Ask Claude to run the job planned in `stage-gates.md`. A good first job is small with a clear result, for example "summarize these three files in 200 words". Watch for the pattern:

1. Claude writes a brief from `briefs/agent-brief.md`.
2. A cheap member reads and drafts.
3. Python measures the draft with `checks/check_numbers.py`.
4. Claude compares with the sources and marks anything without a check as "unverified".
5. You approve.

If any of these steps is skipped, say so. The setup gets better every time you correct it.

## What to add next

| When you notice | Add | Guide |
|---|---|---|
| Reading jobs are slow or expensive | Gemini through `agy` as the reader; the smallest Claude model stays as the fallback | [04](04-choosing-the-model-per-stage-and-controlling-cost.md), [06](06-parallel-work-and-its-limits.md) |
| You need images, covers, design work, title ideas or a second opinion on a written script | ChatGPT, in Chrome or through the Codex CLI | [01](01-the-manager-and-the-team.md) |
| You use Claude Code and Codex on the same project | `recent_sessions.py` and the rules for sharing a project | [07](07-memory-and-handing-over-to-a-new-conversation.md) |
| You work with long documents or recordings | NotebookLM through MCP | [08](08-reading-and-research-pipeline.md) |
| The same rule is checked by eye again and again | A new rule in `checks/rules.json`, or a new small check script | [03](03-verification.md) |
| Conversations get long | The handoff routine and a note checker | [07](07-memory-and-handing-over-to-a-new-conversation.md) |
| Agents drift from your rules | Rule files, named in every brief | [02](02-delegating-with-a-brief.md) |
| A job has several stages | A filled `stage-gates.md` per job | [05](05-gates-and-human-approval.md) |

## Install commands, for when you choose to add a member

| Member | Install | Sign in |
|---|---|---|
| Codex CLI | OpenAI's Codex CLI (npm package `@openai/codex`) | Yourself, with your ChatGPT account |
| Gemini via `agy` | Google's Antigravity site | Yourself, with your Google account |
| NotebookLM MCP | A community package that needs `uv` (astral.sh/uv): `uv tool install notebooklm-mcp-cli` | `nlm login`, you sign in yourself; the login session is stored on your machine |
| ffmpeg (for media files) | ffmpeg.org, then add it to your PATH | none |

After installing, test each new member with one tiny job, for example:

```bash
codex exec --skip-git-repo-check -m gpt-6.3-astra "Reply with one word: ready"
```

## Checks for your setup

| Check | Pass when |
|---|---|
| `CLAUDE.md` has no `{{` left | Python finds none |
| `team.md` lists only tools you have | You confirm |
| Every member in `team.md` answered a test job | Each printed an answer |
| `checks/check_numbers.py --selftest` | `SELFTEST OK` |
| The "always ask first" list is in `CLAUDE.md` | You confirm |
| The first job ran with a brief, a Python check and your approval | You saw all three |

## Prompts you can copy

- The bootstrap prompt above.
- "Read my CLAUDE.md and team.md and tell me which rules of the playbook are missing."
- "Add NotebookLM to my team. Tell me what to install, ask before installing, and leave the sign-in to me."
- "Add a rule to checks/rules.json: at most 1,000 words. Run the selftest and show me the output."
- "Run my first job the playbook's way and tell me at each step who did what and who checked it."
