# 02. Delegating with a brief

**What you learn:** how to hand a job to a sub-agent so that it does exactly that job, follows your rules, reports in a form you can check, and stops when it would otherwise guess.

[Back to the README](../README.md) · Previous: [01. The manager and the team](01-the-manager-and-the-team.md) · Next: [03. Verification](03-verification.md)

## The principle

A **brief** is the short written order the manager gives a sub-agent. A sub-agent knows only what the brief says. If the brief is vague, the agent fills the gaps with its own taste, and you get work that looks fine and follows nobody's rules.

The author's briefs always do four things:

1. **Name the rule file.** The rules live in a file, not in the manager's memory and not retyped in each brief.
2. **Ask for a report that cites the rule behind every change.** "Shortened the title (rule 4: at most 60 characters)" can be checked. "Improved the title" cannot.
3. **Stop and ask when no rule exists.** An agent that meets a decision no rule covers writes the question down and stops. It does not guess.
4. **Never rewrite the user's own words.** Titles and texts the user wrote are only ever suggested, with a reason. The user decides.

## The parts of a brief

The copy-ready version is [starter/agent-brief.md](../starter/agent-brief.md).

| Part | What goes in it | Why it is there |
|---|---|---|
| Goal | One or two sentences: what must exist at the end | The agent knows when it is done |
| Rule source | The path to the rule file | One source of truth, cited in every change |
| Allowed inputs | The files and folders it may read | Keeps the agent off private or unrelated material |
| Output format | The exact shape: table columns, list, word limit, file name | Python can measure a known shape |
| Must not | Approve, score, change the user's words, invent, delete, publish, spend | Draws the lines in writing |
| Report format | What, where, which rule, for every change or claim | The checker can follow each change to its reason |
| Stop and ask | What to do when no rule fits | Guesses stay out of your work |
| Time | Say at once if no output is possible | The manager moves the job after 3 minutes of silence |

## How it works

1. **Write or find the rule file.** A rule file is a plain text or markdown file of numbered rules for one kind of output. Start small: five rules you really care about.
2. **Copy the brief template** and fill in every field. Write `none` where nothing applies. A field left empty means the brief is not ready.
3. **Give the output a unique file name.** Two jobs writing to the same file overwrite each other. Include the job name and the agent, for example `findings-a-gemini.md`.
4. **Check the brief before sending it.** The checks are listed below and at the bottom of the template.
5. **Send it.** For a command line agent, the brief is the prompt:

   ```bash
   codex exec --skip-git-repo-check -m gpt-6.3-astra "$(cat brief-draft.txt)"
   ```

   ```bash
   agy -p "$(cat brief-findings-a.txt)" --add-dir ./sources --print-timeout 600s
   ```

6. **Start the clock.** If there is no output within 3 minutes, the same brief goes to another agent in parallel ([Guide 06](06-parallel-work-and-its-limits.md)).
7. **Read the report, not only the output.** Every change must name its rule. A change without a rule goes back, or to you.

## Checks

| Check | How | Pass when |
|---|---|---|
| Brief complete | Search the brief for `{{` | None left |
| Rule file exists | Open the path | It opens |
| Inputs exist and are allowed | Open each path, compare with the private list | All open, none private for an outside agent |
| Output name unique | Compare with running jobs | No clash |
| Every change cites a rule | Python counts report lines without a `rule:` field | Zero |
| User's own text untouched | Python compares the user's original lines with the output | Identical, or only suggested in a separate list |
| Questions answered | Look at the top of the output file | Any "stop and ask" question has gone to you |

A small example of the "every change cites a rule" check, if the report is a markdown list:

```python
import re, sys
lines = [l for l in open(sys.argv[1], encoding="utf-8") if l.lstrip().startswith("-")]
missing = [l for l in lines if not re.search(r"\brule:\s*\S", l)]
print(f"changes: {len(lines)}, without rule: {len(missing)}")
print("PASS" if not missing else "FAIL")
```

## What we do now and why

| Situation | What to do | Why |
|---|---|---|
| The same rules are typed into many briefs | Move them to one rule file and name it | One place to change; no copy drifts |
| A rule changes | Change the rule file and its checker in the same job, then run the checker's self-test | A checker that lags behind keeps passing drafts that break the new rule |
| An agent rewrote the user's title | Put the original back, keep the agent's version as a suggestion | The user's words are the user's |
| An agent made a choice no rule covers | Treat it as a question for the user | Stop and ask keeps guesses out |

## Illustrative example: a document review brief

*Illustrative example, not a record of a real run.*

```text
BRIEF: policy-review
Agent: ChatGPT via codex exec
Output file: policy-review-codex.md

1. GOAL  List every place in policy.md that conflicts with rules.md.
2. RULE SOURCE  rules.md
3. ALLOWED INPUTS  policy.md, rules.md
4. OUTPUT FORMAT  Markdown list. One line per conflict.
5. YOU MUST NOT  Approve anything. Rewrite policy.md. Invent rules.
6. REPORT FORMAT  - what: ... | where: policy.md section ... | rule: R..
7. STOP AND ASK  If a passage is unclear and no rule decides it, write
   the question at the top of the file and stop.
```

The manager then runs the "every change cites a rule" check on the output, and a mid-size Claude model compares each listed conflict with the two files.

## Evidence from the author's work

The author runs every sub-agent from a brief that names its rule file. Agents report each change with its rule, stop and ask when no rule exists, and never rewrite the author's own titles or texts; they suggest. The same habit keeps instructions and checkers in step: the author changes a master prompt (a long instruction file reused for every job of one kind) and its Python checker in the same job and runs the checker's self-test. The sibling repository [check-ai-writing-kit](https://github.com/jenny-gecglr/check-ai-writing-kit) turns that into a tool.

## Prompts you can copy

- "Write a brief for Gemini from starter/agent-brief.md: read the files in ./sources and list findings with file references. Rule file: rules/research.md."
- "Check this brief before sending it: any empty fields, missing files, private inputs or a clashing output name?"
- "Read the agent's report and list every change that does not cite a rule."
- "The agent changed my own title. Put my original back and show its version as a suggestion with the reason."
- "No rule covers this. Stop and ask me instead of choosing."

## Checklist

- [ ] Rule file exists and is named in the brief
- [ ] Every field filled, `none` where nothing applies
- [ ] Unique output file name
- [ ] Report format asks for the rule behind every change
- [ ] Stop and ask line present
- [ ] The user's own words are protected
