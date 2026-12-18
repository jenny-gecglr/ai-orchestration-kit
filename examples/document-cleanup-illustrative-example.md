# Illustrative example: cleaning up a folder of documents

*Illustrative example, not a record of a real run.* It shows the method on a job where the risky step is deletion, so the gates matter more than the speed.

[Back to the README](../README.md)

## The job

A shared folder holds about 120 documents written over several years: guides, checklists, meeting notes. Many overlap, some are outdated, some link to files that no longer exist. You want one clean set, and nothing removed without your say.

## Stages and gates

| # | Stage | Who | Output | Gate | Verified by |
|---|---|---|---|---|---|
| 1 | Inventory | Python | `inventory.csv`: name, size, date, headings, links | Every file listed once | Python |
| 2 | Broken links and empty files | Python | `link-report.md` | Every link tested | Python |
| 3 | Find overlaps | Gemini and ChatGPT read in groups, at most 2 jobs per agent | `overlap-<group>-<agent>.md` | Every overlap names both files and the shared section | Python (format), then mid-size model (meaning) |
| 4 | Propose a plan | Mid-size Claude model | `plan.md`: keep, merge, archive, each with a reason | Every file has exactly one action and a reason | Python |
| 5 | Approve the plan | You | Your yes, file by file or group by group | Nothing moves without it | You |
| 6 | Merge | Mid-size Claude model, your own texts only suggested | Merged documents | No section lost: headings before and after compared | Python |
| 7 | Archive, not delete | Manager | Old files moved to an archive folder | Archive count equals plan count | Python |
| 8 | Permanent deletion, if ever | You | | Only on your explicit yes | You |

## What makes this safe

- **Python does the inventory and the link test.** No model is asked to count files or test links.
- **Readers only report overlaps.** They do not decide what goes.
- **Every proposed action has a reason**, and Python checks that no file is missing from the plan.
- **Archive before delete.** Permanent deletion is a separate gate, and it is yours.
- **Your own documents are never rewritten.** Merges of texts you wrote are offered as suggestions.

## A brief for stage 3

```text
BRIEF: overlap-group-04
Agent: Gemini via agy
Output file: overlap-group04-gemini.md
1. GOAL  List sections in these 10 files that say the same thing.
2. RULE SOURCE  rules/cleanup.md
3. ALLOWED INPUTS  ./groups/04/
4. OUTPUT FORMAT  - fileA, heading | fileB, heading | what overlaps, one line
5. YOU MUST NOT  Decide what to keep. Edit any file. Approve anything.
6. REPORT FORMAT  One line per overlap, as above, with the rule if one applies.
7. STOP AND ASK  If two files contradict each other, list it under
   "Contradictions" at the top and do not choose.
```

## A Python check for stage 4

```python
import csv, re, sys
files = {r["name"] for r in csv.DictReader(open(sys.argv[1], encoding="utf-8"))}
plan = open(sys.argv[2], encoding="utf-8").read().splitlines()
actions = {}
for line in plan:
    m = re.match(r"-\s*(\S+):\s*(keep|merge|archive)\b.*reason:\s*\S", line)
    if m:
        actions.setdefault(m.group(1), []).append(m.group(2))
no_action = sorted(files - actions.keys())
double = sorted(f for f, a in actions.items() if len(a) > 1)
print(f"files {len(files)}, planned {len(actions)}, no action {len(no_action)}, more than one {len(double)}")
print("PASS" if not no_action and not double else "FAIL", *no_action, *double)
```

## Use it for other work

The same shape fits any cleanup where removal is the risky step: a shared drive, a mailbox folder, a list of old tasks, a code repository's unused files. Python lists and tests, readers report, a mid-size model proposes with reasons, and you approve before anything moves.
