# 03. Verification

**What you learn:** who checks what, in which order, how many times, and what counts as proof.

[Back to the README](../README.md) · Previous: [02. Delegating with a brief](02-delegating-with-a-brief.md) · Next: [04. Choosing the model per stage](04-choosing-the-model-per-stage-and-controlling-cost.md)

## The principle

Six rules, used together:

1. **The producer is never the checker.** Whatever a member makes is checked by someone else.
2. **Python first.** Everything that can be counted, compared or looked up is measured by code.
3. **A mid-size model only for the rest.** A mid-size Claude model checks only what code cannot measure, such as whether a sentence says what the source says. Work written by the large model is the exception: a separate session of the same size checks it.
4. **No model approves another.** A checkmark comes only from the output of check code. With no code, the item is marked "unverified".
5. **Two rounds at most.** A piece of work gets at most two verification rounds. After that, the open issue goes to you as a short report.
6. **Never trust one tool's claim alone.** When something matters, measure it a second way.

Gemini and ChatGPT do not appear anywhere in this list as checkers. Gemini reads, watches, searches and drafts. ChatGPT draws, designs and gives ideas. Neither of them ever checks, scores or approves.

## The checking order

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Georgia, serif","primaryColor":"#1F3026","primaryTextColor":"#C7B3A3","primaryBorderColor":"#8F8E66","lineColor":"#8F8E66","tertiaryTextColor":"#C7B3A3","edgeLabelBackground":"#1F3026"}}}%%
flowchart TD
    O["Output from a member"] --> P{"Python: everything measurable"}
    P -- "FAIL" --> R{"Round 1 or 2?"}
    R -- "yes" --> X["Back to the producer<br/>with the FAIL lines"]
    X --> O
    R -- "no, round 2 is used" --> U["Short report to you"]
    P -- "PASS" --> M["Mid-size Claude, or a separate<br/>large session for large model work:<br/>only what Python cannot measure"]
    M --> S["Manager: compare with the source"]
    S --> V{"Every item has a check?"}
    V -- "yes" --> Y["Marked checked"]
    V -- "no" --> N["Marked unverified,<br/>shown to you"]
    classDef cBase fill:#1F3026,stroke:#8F8E66,color:#C7B3A3,stroke-width:1.5px
    classDef cAsk fill:#582377,stroke:#A3787B,color:#E6D9CC,stroke-width:1.5px
    classDef cGate fill:#A3787B,stroke:#C7B3A3,color:#1D0C15,stroke-width:1.5px
    classDef cTool fill:#8F8E66,stroke:#C7B3A3,color:#1D0C15,stroke-width:1.5px
    classDef cOut fill:#77732C,stroke:#C7B3A3,color:#F2E8DD,stroke-width:1.5px
    class O,X cBase
    class P,R,V cGate
    class M,S cTool
    class Y,N,U cOut
```

## What Python can and cannot measure

| Python can measure | Python cannot judge |
|---|---|
| Word and character counts, sentence length | Whether a sentence is true |
| Banned and required phrases | Whether the tone is right |
| Repetition, for example the most repeated 4-word sequence | Whether two images look alike |
| Whether every listed file exists, its size, its format | Whether a picture shows the right thing |
| Whether every finding has a source reference | Whether the source really says it |
| Durations, counts per group, totals that must match | Taste |
| Whether two numbers that must be equal are equal | Meaning |

The left column is Python's job. The right column goes to a mid-size Claude model (a separate large session for work by the large model) and then the manager, and anything still open is marked "unverified" for you.

## How it works

1. **Before the work starts, list the checks.** For each output, write which rules can be measured and which cannot. This list goes into [starter/stage-gates.md](../starter/stage-gates.md).
2. **Write the Python checks first.** Start with [starter/check_numbers.py](../starter/check_numbers.py) and a rules file:

   ```bash
   python starter/check_numbers.py draft.md --rules starter/rules.example.json
   ```

   It prints the raw numbers, then one PASS or FAIL line per rule, and exits with 0 (all pass), 1 (something does not pass) or 2 (input problem).
3. **Round 1.** Run the checks. If any line says FAIL, send the FAIL lines back to the producer, not your own rewrite.
4. **Round 2.** Run the checks that failed again on the new version. A script that measures everything in one run, such as `check_numbers.py`, is simply run again. If something still does not pass, stop. Write a short report: what is still open, what was tried, and the choices (fix by hand, accept, drop). The decision is yours.
5. **Model check for what is left.** A mid-size Claude model (for work by the large model, a separate large session) gets a brief listing only the unmeasurable questions, for example "does each finding match a passage in its source file? Quote the passage."
6. **Manager's own comparison.** The manager opens the sources and compares. This is the main session's only reading job: the final check.
7. **Label honestly.** Every item ends as "checked" (with the code or comparison that proves it) or "unverified" (with the reason).

## Who may check whom, and when to stop

- **A smaller model never approves a larger model's work.** It can miss what the larger one got wrong. Work by the large model is checked by Python and by a separate session of the same size that did not write it, after you say yes to that session. A smaller model may read along, but its reading is not a check.
- **Do not run the same test twice.** When a report contains the output of the check code, the manager does not run the same test again just to be sure. Measuring an important claim a second way is a different test, and it stays.
- **After a fix, run only the check that failed.** A new full round for one small fix costs time and tokens.

## Gates

| Gate | Verified by | Pass when |
|---|---|---|
| Measurable rules | Python | Every line PASS |
| Unmeasurable rules | Mid-size Claude model; for work by the large model, a separate large session | Each answer quotes the source |
| Final comparison | Manager | No claim without a source passage |
| Open items | You | You decided on each "unverified" item |

## What we do now and why

| Situation | What to do | Why |
|---|---|---|
| A tool reports something important, such as the presence of a sound or a fact | Measure it a second way before relying on it | An analysis tool once reported sound that a measurement showed was not there |
| Something must match a real object or document | Use real references and write a side-by-side comparison into the report | Python cannot judge visual similarity, and text-only results drifted from the real source |
| A fix and check loop is on its third round | Stop and report | Two rounds is the limit; after that, the issue needs a decision |
| A model says another model's work is fine | Do not treat it as a checkmark | Models never approve each other |
| A rule changed | Change the checker in the same job and run its self-test | The checker must always match the current rules |

## Illustrative example: data cleanup

*Illustrative example, not a record of a real run.* A spreadsheet export of 2,000 contacts must be cleaned before import.

| Item | Producer | Checker | Proof |
|---|---|---|---|
| Duplicate rows removed | Small Claude model writes the cleanup script | Python counts rows before and after, and duplicates left | Counts printed, duplicates left = 0 |
| Email column format | Same script | Python pattern check on every row | Rows that do not match = 0 |
| Company names merged ("Acme Ltd" and "Acme Limited") | Gemini proposes merges | Mid-size Claude model checks each proposed merge against the raw rows | Each merge listed with both raw rows |
| Which merges to accept | | You | Your yes per group |

Nothing in this table is checked by the member that produced it.

## Evidence from the author's work

The author uses this order on every job: Python first, a mid-size Claude model only for the rest (a separate large session when the large model did the work), at most two rounds, and "unverified" for anything without check code. When generating images that had to match real technical drawings, the author learned that Python can confirm the set is complete (files, names, counts, no missing source rows) but cannot judge likeness, so a side-by-side comparison goes into the report for a person to look at. The sibling repository [ai-image-video-checks-kit](https://github.com/jenny-gecglr/ai-image-video-checks-kit) shows how far measurement can go on generated media.

## Prompts you can copy

- "List the rules for this output and split them into 'Python can measure' and 'needs a model'. Write the Python checks first."
- "Run the checks. If anything does not pass, send only the FAIL lines back to the producer. This is round 1 of 2."
- "Round 2 did not pass. Stop and write me a short report: what is open, what was tried, my options."
- "For each finding, quote the passage in its source file that supports it. Mark any finding without a passage as unverified."
- "Show me every item that is marked unverified and why."

## Checklist

- [ ] Checks listed before the work starts
- [ ] Python checks written for everything measurable
- [ ] Producer and checker are different members
- [ ] At most two rounds, then a report
- [ ] Every item ends as "checked" with proof, or "unverified" with a reason
