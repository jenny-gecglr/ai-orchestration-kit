# Illustrative example: a research summary from five files

*Illustrative example.* This shows how the method runs on a general job. The steps are realistic but not a record of one real run, with one exception: the Python output below is the real, unedited output of [measure_before_you_trust.py](measure_before_you_trust.py) on [sample.txt](sample.txt).

[Back to the README](../README.md)

## The job

You have five study files about remote work and team communication. You want a one-page summary with every finding traced to its file, by the end of the day.

## Stages and gates

| # | Stage | Who | Output | Gate | Verified by |
|---|---|---|---|---|---|
| 1 | Plan | Manager | `stage-gates.md`, two briefs | Every brief complete, inputs exist | Python |
| 2 | Read files 1 to 3 | Gemini via `agy` | `findings-a-gemini.md` | Every finding has a `[source: ...]` marker | Python |
| 3 | Read files 4 and 5, draft | Gemini via `agy`, second job | `findings-b-gemini.md`, `draft.md` | Same marker rule; draft limits pass | Python |
| 4 | Merge findings | Small Claude model | `findings.md` | No finding lost in the merge | Python (line counts) |
| 5 | Meaning check | Mid-size Claude model | `check-report.md` | A quote from the source for each finding | Manager |
| 6 | Final summary | Manager | `summary.md` | You say yes | You |

## Step by step

**1. Plan.** The manager writes two briefs from [starter/agent-brief.md](../starter/agent-brief.md). Both name the same rule file, `rules/summary.md`, and ask for one finding per line in this form:

```text
- Teams that kept written notes of decisions repeated fewer decisions [source: file2, section 3]
```

**2 and 3. Read in parallel.** Two Gemini jobs, started 25 seconds apart, each with its own output file:

```bash
agy -p "$(cat brief-a.txt)" --add-dir ./sources-a --print-timeout 600s > findings-a-gemini.md &
sleep 25
agy -p "$(cat brief-b.txt)" --add-dir ./sources-b --print-timeout 600s > findings-b-gemini.md &
wait
```

Brief B also asks for the first draft. The manager saves that part of the answer as `draft.md`.

**Measure the draft, round 1.** The draft is checked by Python, not by a model. Real output:

```text
$ python -I -X utf8 examples/measure_before_you_trust.py examples/sample.txt --banned "let's dive in" "in today's world"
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
```

The manager sends only the two FAIL lines back to the drafting agent. It does not rewrite the draft itself: the producer fixes, someone else checks.

**Round 2.** The new draft is measured again. If something still does not pass, the manager stops and writes you a short report instead of a third round.

**4. Merge.** The small Claude model merges the two findings files. Python compares line counts before and after, so no finding disappears.

**5. Meaning check.** A mid-size Claude model gets a brief with one question per finding: "Quote the passage in the source that supports this." Findings without a passage are marked "unverified".

**6. Final comparison and your decision.** The manager reads the sources for the final check and presents:

```text
Summary ready: summary.md (passed all Python checks in round 2)
Findings: all traced to a source passage except 2, marked unverified:
  - "effect lasts longer than one year" (no passage found in any file)
  - "smaller teams benefit more" (file 4 says the opposite in section 2)
Both are left out of the summary. Approve the summary?
```

## Who wrote it, who checked it, what proved it

| Output | Who wrote it | Who checked it | What proved it |
|---|---|---|---|
| Findings A | Gemini | Python, then the mid-size model | Marker count, then quotes |
| Findings B and draft | Gemini | Python, then the mid-size model | PASS lines, then quotes |
| Merged findings | Small Claude model | Python | Line counts match |
| Summary | Manager | You | Your yes |

## Try it

```bash
python examples/measure_before_you_trust.py examples/sample.txt --banned "let's dive in" "in today's world"
python starter/check_numbers.py examples/sample.txt --rules starter/rules.example.json
```
