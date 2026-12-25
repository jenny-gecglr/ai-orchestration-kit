# 05. Gates and human approval

**What you learn:** how to cut a job into stages, how to design a gate for each stage, and which steps always wait for you.

[Back to the README](../README.md) · Previous: [04. Choosing the model per stage](04-choosing-the-model-per-stage-and-controlling-cost.md) · Next: [06. Parallel work and its limits](06-parallel-work-and-its-limits.md)

## The principle

A **stage** is one part of a job with one output. A **gate** is the checkpoint at the end of a stage: a yes or no question that must be answered yes before the next stage starts. Gates make a long job safe to hand around, because every member starts from something that has already been checked.

Some gates can only be passed by you. These are the steps that cannot be undone, that cost real money, or that you have kept for yourself:

- spending money or credits,
- publishing or sending anything,
- permanent deletion,
- the final version of the output,
- using the largest model,
- handing a technical job to Codex when Claude's usage limit is not enough.

An agent can prepare everything up to such a gate. The step itself waits for your clear yes.

## Designing good gates

| A good gate | A weak gate |
|---|---|
| "Every finding has a file reference" | "Findings look complete" |
| "Total length is between 800 and 1,200 words" | "Length is fine" |
| "Every file in the list exists and is not empty" | "Files are ready" |
| "The user said yes to the final version" | "Probably approved" |

A good gate names who answers it: Python when it can be measured, a mid-size Claude model when it cannot, and you when it is a decision. Write that down before the work starts, in [starter/stage-gates.md](../starter/stage-gates.md).

## How it works

1. **Write the stages.** One output each. If a stage has two outputs, it is two stages.
2. **Write one gate per stage** as a yes or no question.
3. **Name the verifier** for each gate: Python, mid-size model or you. For work by the large model, a separate large session takes the place of the mid-size model.
4. **Mark the user gates.** Any stage that spends, publishes, deletes, finalizes, uses the large model or hands a technical job to Codex is marked "waiting for user" from the start.
5. **Run stage by stage.** The manager does not start stage N+1 before gate N has passed. If you ask to skip ahead, the manager tells you which gate is still open.
6. **Count rounds.** Each gate allows at most two verification rounds. After round 2, the manager writes a short report and you decide.
7. **Record decisions.** Every decision the manager makes on your behalf, such as choosing between two equal options, goes into the decisions file as one line with its reason ([Guide 07](07-memory-and-handing-over-to-a-new-conversation.md)).
8. **After a yes, move on.** The next stage starts without asking again. The manager stops only at the next gate that is yours. A yes to one gate never covers publishing or deleting at a later one, and it covers later spending only when that was on the list in step 9.
9. **Collect the permissions you can foresee.** For a long job, the manager lists what it will need (downloads, credits, tools, with amounts) and asks once at the start of the job, not piece by piece. A yes covers exactly what is on the list, up to the amounts given. Publishing, permanent deletion, the final version, using the large model and a technical job for Codex are still asked at their own moment, and so is anything outside the list.
10. **Leave other programs alone.** The manager does not close a program or process it did not start, and asks before starting heavy work on a computer you are using.
11. **Ask clearly at user gates.** One question, with what will happen, what it costs and whether it can be undone.

## How a user gate question looks (illustrative)

```text
Gate 5 is ready: publish the report to the shared folder.
  What happens: report-final.md is copied to the team folder.
  Can it be undone: you can delete the copy, but people may have read it.
  Checks passed: length, sources, banned phrases (Python); content (manager).
  Unverified: 1 item, the chart caption wording.
Publish now?
```

## The stage sheet

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Georgia, serif","primaryColor":"#1F3026","primaryTextColor":"#C7B3A3","primaryBorderColor":"#8F8E66","lineColor":"#8F8E66","tertiaryTextColor":"#C7B3A3","edgeLabelBackground":"#1F3026"}}}%%
flowchart LR
    S1["Stage 1"] --> G1{"Gate 1<br/>Python"}
    G1 -- "yes" --> S2["Stage 2"]
    S2 --> G2{"Gate 2<br/>mid model"}
    G2 -- "yes" --> S3["Stage 3"]
    S3 --> G3{"Gate 3<br/>you"}
    G3 -- "yes" --> D["Done"]
    classDef cBase fill:#1F3026,stroke:#8F8E66,color:#C7B3A3,stroke-width:1.5px
    classDef cAsk fill:#582377,stroke:#A3787B,color:#E6D9CC,stroke-width:1.5px
    classDef cGate fill:#A3787B,stroke:#C7B3A3,color:#1D0C15,stroke-width:1.5px
    classDef cOut fill:#77732C,stroke:#C7B3A3,color:#F2E8DD,stroke-width:1.5px
    class S1,S2,S3 cBase
    class G1,G2 cGate
    class G3 cAsk
    class D cOut
```

## Checks

| Check | How | Pass when |
|---|---|---|
| Every stage has one gate | Read the stage sheet | One yes or no question per row |
| Every gate has a verifier | Read the stage sheet | No empty "verified by" cell |
| User gates marked | Read the stage sheet | Spending, publishing, deleting, final output, large model and Codex technical job rows say "waiting for user" |
| No stage started early | Compare start times with gate results | Every stage started after its previous gate passed |
| Rounds within limit | Read the round column | No value above 2 |

## What we do now and why

| Situation | What to do | Why |
|---|---|---|
| You want to jump ahead | The manager names the open gate first | Later stages built on an unchecked stage often have to be redone |
| A batch of many similar outputs | Make one trial item, show it, wait for a yes, then make the rest | A full batch started before the style was settled was not what was wanted |
| One part keeps coming out weak | Leave it out and show what you have | Regenerating without end costs time and credits without a better result |
| A step would spend credits | Ask, with the amount if known | Spending always waits for the user |
| Intermediate files pile up | Delete only after the final output is delivered, and only with your yes | Deletion waits for the user |

## Illustrative example: a monthly report

*Illustrative example, not a record of a real run.*

| # | Stage | Gate | Verified by |
|---|---|---|---|
| 1 | Collect the month's notes | Every week of the month has at least one note | Python |
| 2 | Extract figures | Every figure has a source file and line | Python |
| 3 | Draft | Length and sentence limits pass, no banned phrases | Python |
| 4 | Content check | Every statement matches its source | Mid-size Claude model, then manager |
| 5 | Final version | You say yes | You |
| 6 | Send to the team | You say yes | You |

## Evidence from the author's work

The author runs every long job as stages with gates, and Python checks every measurable rule at each gate. Some gates are only ever passed by the author: a full final render starts only when the author says the words "final render", intermediate files are deleted only after delivery and with permission, and credits or money are never spent without asking. When building a set of about 35 images of one object, the author first showed one trial image on a plain background and waited for approval before making the full set.

## Prompts you can copy

- "Cut this job into stages with one output each, and give every stage a yes or no gate and a verifier."
- "Mark every stage that spends, publishes, deletes, finalizes, uses the large model or hands a technical job to Codex as waiting for me."
- "Before we make all of them, make one trial item and show it to me."
- "Which gate is still open? Do not start the next stage until it passes."
- "Write the user gate question for publishing: what happens, can it be undone, what passed, what is unverified."

## Checklist

- [ ] One output per stage
- [ ] One yes or no gate per stage, with a named verifier
- [ ] User gates marked from the start
- [ ] One trial before any batch
- [ ] At most two rounds per gate
- [ ] Decisions made for you are logged with a reason
