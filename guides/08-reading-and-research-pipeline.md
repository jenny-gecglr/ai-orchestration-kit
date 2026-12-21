# 08. Reading and research pipeline

**What you learn:** how to turn a pile of sources into a report you can trust, with cheap agents doing the reading, NotebookLM handling long sources, Python checking the structure and the manager checking claims against the sources.

[Back to the README](../README.md) · Previous: [07. Memory and handing over](07-memory-and-handing-over-to-a-new-conversation.md) · Next: [09. Build your own setup](09-build-your-own-setup.md)

## The principle

Research is mostly reading, and reading is the cheapest kind of work to delegate. The risk is that a reader says something the source does not say. So the pipeline keeps two things separate all the way through:

- **What the source says**, kept verbatim and never retyped by a model, and
- **What a model says about it**, always labelled as a summary or a finding, with a reference back to the source.

A finding without a reference is not used. A finding with a reference is checked against that passage before it reaches the report.

## The pipeline

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Georgia, serif","primaryColor":"#1F3026","primaryTextColor":"#C7B3A3","primaryBorderColor":"#8F8E66","lineColor":"#8F8E66","tertiaryTextColor":"#C7B3A3","edgeLabelBackground":"#1F3026"}}}%%
flowchart TD
    S["Sources"] --> P{"Private?"}
    P -- "yes" --> C["Claude reads them"]
    P -- "no" --> R["Cheap readers:<br/>Gemini, NotebookLM"]
    R --> F["Findings, each with a reference"]
    C --> F
    F --> Y{"Python: every finding<br/>has a reference?"}
    Y -- "no" --> R
    Y -- "yes" --> M["Mid-size Claude: does the<br/>source say it? Quote it."]
    M --> D["Draft report"]
    D --> Z{"Python: length, banned<br/>phrases, sources listed"}
    Z -- "yes" --> K["Manager compares with sources"]
    K --> U{"You approve"}
    classDef cBase fill:#1F3026,stroke:#8F8E66,color:#C7B3A3,stroke-width:1.5px
    classDef cAsk fill:#582377,stroke:#A3787B,color:#E6D9CC,stroke-width:1.5px
    classDef cGate fill:#A3787B,stroke:#C7B3A3,color:#1D0C15,stroke-width:1.5px
    classDef cTool fill:#8F8E66,stroke:#C7B3A3,color:#1D0C15,stroke-width:1.5px
    classDef cOut fill:#77732C,stroke:#C7B3A3,color:#F2E8DD,stroke-width:1.5px
    class S,F,D cBase
    class P,Y,Z cGate
    class R,C,M,K cTool
    class U cAsk
```

## Who does what

| Step | Member | Output |
|---|---|---|
| Find sources on the web, including deep searches | Gemini via `agy` | `search-<topic>-gemini.md` with the address of every page used |
| Second research pass, only when the Gemini result is not good enough | ChatGPT via `codex exec` | `search-<topic>-codex.md`, same format |
| Sort sources, mark private ones | Manager | `sources.md` with one line per source |
| Read short files | Gemini via `agy`; the small Claude model if Gemini is silent | `findings-<piece>-<agent>.md` |
| Long sources: transcripts, summaries, questions | NotebookLM via MCP | Verbatim transcript files, labelled summaries |
| Merge findings | Small Claude model | `findings.md` |
| Reference check | Python | PASS or FAIL |
| Does the source say it? | Mid-size Claude model | `check-report.md` with quotes |
| Draft | Mid-size Claude model | `draft.md` |
| Draft measurements | Python (`starter/check_numbers.py`) | PASS or FAIL lines |
| Final comparison | Manager | Notes on the draft |
| Approval | You | Your yes |

## How it works

1. **List the sources** in `sources.md`, one per line, each with a short id (S1, S2, ...). Mark private ones; they go only to Claude. If sources still have to be found, Gemini searches the web for them first (a search brief names the question and asks for the address of every page it used). The manager opens the addresses and checks them briefly, and uses its own web search only when Gemini finds nothing. When Gemini returns a result that is not good enough, ChatGPT through Codex can do a second research pass from the same brief. Search wording never contains private material.
2. **Brief the readers.** The output format asks for one finding per line with its source id and location, for example `- Remote teams kept fewer meetings [source: S3, section 2]`. The brief says: if it is not in the sources, write "not in the sources".
3. **Use NotebookLM for long sources.** Through its MCP connection, the tools the author has used are `notebook_list` (find the notebook), `notebook_get` (see its sources) and `notebook_query` (ask a question about them). A verbatim transcript is saved straight to a file and never retyped by a model; the [youtube-to-second-brain](https://github.com/jenny-gecglr/youtube-to-second-brain) repository uses `nlm source content` for that. Summaries from NotebookLM are labelled as NotebookLM's summaries.
4. **Run the reading jobs** at most two at a time per agent ([Guide 06](06-parallel-work-and-its-limits.md)).
5. **Merge** the findings with the small model, keeping every reference.
6. **Check references with Python.** Every finding line must contain a source marker. The starter checker can do this with two rules in a JSON file:

   ```json
   { "max_lines_without_source": 0, "source_marker": "[source:" }
   ```

   ```bash
   python starter/check_numbers.py findings.md --rules rules-findings.json
   ```

7. **Check meaning with a mid-size model.** For each finding: quote the passage that supports it. No passage means "unverified", and the finding stays out of the report unless you decide otherwise.
8. **Draft, then measure the draft** with your report rules (length, sentence length, banned phrases, required sections).
9. **The manager compares** the draft with the sources and lists anything still unverified.
10. **You approve** the report and decide on each unverified item.

## Setting up NotebookLM for this

| Step | Command or action |
|---|---|
| Install the command line tool | `uv tool install notebooklm-mcp-cli` |
| Sign in | `nlm login`, you sign in to Google yourself |
| Browser profile | The author signs in from a separate Chrome profile, because Chrome 136 and later blocked this in the main profile |
| Passwords and phone approval | Always yours; Claude never types or stores them |
| Long calls | The author raised the MCP timeouts to 120000 ms |

## Checks

| Check | Verified by | Pass when |
|---|---|---|
| Every finding has a source reference | Python | Lines without a reference = 0 |
| Every finding is supported | Mid-size Claude model | A quote for each, or "unverified" |
| Transcripts are verbatim | Python compares the saved file with the export, byte for byte | Identical |
| Summaries are labelled | Python searches for the label | Every summary file has it |
| Draft rules | Python | All PASS |
| No private source sent out | Manager compares inputs with the private list | No match |

## What we do now and why

| Situation | What to do | Why |
|---|---|---|
| A reader states something important | Find the passage before using it | Readers can be wrong in a plausible way |
| A transcript is needed | Use Gemini or NotebookLM, not a paid credit-based tool | Cheaper members do this job well |
| A summary and a source disagree | The source wins | Summaries are a reader's view |
| One tool's claim decides a conclusion | Check it a second way | A single tool's claim is not proof |
| A source is private | Keep it with Claude | Private material never goes to Gemini or ChatGPT |

## Illustrative example: a market overview from 12 reports

*Illustrative example, not a record of a real run.*

| Step | What happens |
|---|---|
| Sources | 12 public reports listed as S1 to S12; 1 internal memo marked private (S13) |
| Reading | Gemini reads S1 to S6 in one job and S7 to S12 in a second, started 25 seconds apart; Claude reads S13 |
| Long report | S4 has 200 pages, so it goes into a NotebookLM notebook and is asked five set questions |
| Merge | Small model merges into `findings.md`, 64 lines |
| Reference check | Python: 3 lines without a source, sent back to the reader, round 2 passes |
| Meaning check | Mid-size model quotes a passage for 60 findings, 4 are "unverified" |
| Draft and measure | Draft passes length and banned phrase checks |
| You | You approve the report and drop 3 of the 4 unverified findings |

## Evidence from the author's work

The author gets transcripts and summaries from Gemini and NotebookLM (the `notebook_list`, `notebook_get` and `notebook_query` tools worked through MCP) and never spends paid, credit-based tools on transcripts. The author also learns from other people's published work only as structure and formula: no sentence is copied or translated.

## Prompts you can copy

- "List these sources with ids, mark the private ones, and plan which reader gets which."
- "Read these files and write one finding per line with [source: id, location]. If it is not in the sources, write 'not in the sources'."
- "Check that every finding has a source reference with Python, then quote the supporting passage for each finding. Mark the rest unverified."
- "Put this long report into NotebookLM and ask it these five questions. Label every answer as NotebookLM's summary."
- "Compare the draft with the sources and list every statement you could not find."

## Checklist

- [ ] Sources listed with ids, private ones marked
- [ ] Every finding has a reference
- [ ] Transcripts verbatim, summaries labelled
- [ ] Meaning checked with quotes
- [ ] Draft measured by Python
- [ ] You decided on every unverified item
