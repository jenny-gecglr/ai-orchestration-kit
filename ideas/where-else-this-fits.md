# Where else this fits

**Everything on this page is an idea, not something the author has done.** The author built and uses the method on media production. The jobs below show how the same pattern could carry other kinds of work. Treat each one as a starting sketch to adapt and test on your own job.

[Back to the README](../README.md)

## The pattern, in three lines

1. **Wide reading by cheap agents.** Gemini reads and drafts, NotebookLM handles long sources, at most two jobs at a time per agent, each from a brief with a rule file. The smallest Claude model takes over when Gemini is silent or the material is private.
2. **Measuring by Python.** Everything that can be counted, compared or looked up is checked by code, with PASS or FAIL lines, at most two rounds.
3. **Decisions and approvals by the human.** You choose, approve, and own every step that cannot be undone.

The manager (Claude Code) plans, writes briefs, tracks gates and compares the result with the source. A mid-size Claude model checks only what Python cannot measure. Anything with no check stays "unverified".

## Research reports

*Idea.*

| Part | Who | Example |
|---|---|---|
| Wide reading | Cheap agents, NotebookLM for long sources | One finding per line with `[source: id, location]` |
| Measuring | Python | Every finding has a source; every source in the list is cited at least once; report length and section rules |
| Meaning check | Mid-size Claude model | A quote for each finding, or "unverified" |
| Decisions | You | Which conclusions to draw, what to leave out |

Gate to watch: no finding reaches the report without a source passage.

## Translation checking

*Idea.*

| Part | Who | Example |
|---|---|---|
| Wide reading | Cheap agents compare source and translation section by section | A list of places where meaning seems to differ |
| Measuring | Python | Same number of paragraphs, headings, list items; every number, date and name in the source appears in the translation; glossary terms used |
| Meaning check | Mid-size Claude model on the flagged places only | Short explanation per flag |
| Decisions | You | The final wording |

Gate to watch: Python's count of numbers and names must match on both sides before anyone discusses style.

## Product listing preparation

*Idea.*

| Part | Who | Example |
|---|---|---|
| Wide reading | Cheap agents read product sheets and draft listings | One draft per product |
| Measuring | Python | Title length, required fields present, banned claims absent, every figure matches the product sheet |
| Meaning check | Mid-size Claude model | Does the listing say anything the sheet does not? |
| Decisions | You | What goes live; publishing is always your step |

Gate to watch: one trial listing approved before the whole catalogue is drafted.

## Document cleanup

*Idea.* Worked through as an [illustrative example](../examples/document-cleanup-illustrative-example.md).

| Part | Who | Example |
|---|---|---|
| Wide reading | Cheap agents find overlaps and outdated parts | Pairs of overlapping sections |
| Measuring | Python | Inventory, broken links, empty files, every file has one planned action |
| Meaning check | Mid-size Claude model | Is the overlap real? |
| Decisions | You | What is merged, archived, or deleted |

Gate to watch: archive before delete; permanent deletion only on your explicit yes.

## Code review

*Idea.*

| Part | Who | Example |
|---|---|---|
| Wide reading | Cheap agents summarize what each changed file does | One summary per file |
| Measuring | The project's tests, linters and type checkers, run by the manager | Pass or fail per tool |
| Meaning check | Mid-size Claude model on risky changes the tests do not cover | A short note per risk |
| Decisions | You | What merges |

Gate to watch: no reviewer agent approves a change; only tests pass or fail, and you decide.

## Meeting and interview notes

*Idea.*

| Part | Who | Example |
|---|---|---|
| Wide reading | NotebookLM or cheap agents summarize recordings or notes | Summary labelled as a summary, transcript kept verbatim |
| Measuring | Python | Every action item has an owner and a date; every decision has a reason |
| Meaning check | Mid-size Claude model | Does each action item appear in the transcript? |
| Decisions | You | What is sent, and to whom |

Gate to watch: sending the notes is your step.

## Data cleanup

*Idea.* Also sketched in [Guide 03](../guides/03-verification.md).

| Part | Who | Example |
|---|---|---|
| Wide reading | Cheap agents propose merges of near-duplicate names | Groups of rows |
| Measuring | Python | Row counts before and after, duplicates left, format of every column |
| Meaning check | Mid-size Claude model | Is each proposed merge the same entity? |
| Decisions | You | Which merges to accept |

## How to try one

1. Pick the smallest real job of that kind you have.
2. Run [Guide 09](../guides/09-build-your-own-setup.md) if you have not set up yet.
3. Write the stages and gates first, with [starter/stage-gates.md](../starter/stage-gates.md).
4. Write one Python check before any agent starts.
5. Keep a note of what you would change, and add it to your rule files.
