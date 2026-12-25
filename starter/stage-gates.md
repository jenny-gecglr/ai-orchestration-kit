# Stages and gates: {{JOB_NAME}}

One row per stage. A stage is not finished until its gate has passed. Write who or what verifies each gate before the work starts, not after. [Guide 05](../guides/05-gates-and-human-approval.md) explains how to design gates.

Rules for this sheet:

- **Gate** is something that can be answered with yes or no.
- **Verified by** is Python when the gate is measurable, a mid-size Claude model when it is not (a separate large session for work by the large model), and the user when it is a decision.
- **Round** counts verification rounds. The limit is 2. After round 2, the open issue goes to the user as a short report.
- **Status** is one of: `open`, `passed`, `unverified`, `waiting for user`, `reported`.

| # | Stage | Output (file) | Gate that must pass | Verified by | Round (max 2) | Status |
|---|---|---|---|---|---|---|
| 1 | {{stage}} | {{file}} | {{yes or no question}} | {{Python script / mid model / user}} | 0 | open |
| 2 | {{stage}} | {{file}} | {{yes or no question}} | {{...}} | 0 | open |
| 3 | {{stage}} | {{file}} | {{yes or no question}} | {{...}} | 0 | open |
| 4 | {{stage}} | {{file}} | {{yes or no question}} | {{...}} | 0 | open |
| 5 | Final output | {{file}} | The user says yes | User | 0 | waiting for user |

## Stages that always end with the user

Mark these rows `waiting for user` and do not start them without a clear yes:

- [ ] Spending money or credits
- [ ] Publishing or sending
- [ ] Permanent deletion
- [ ] The final version of the output
- [ ] Using the large Claude model
- [ ] Handing a technical job to Codex when Claude's usage limit is not enough

## Reports after round 2

| Stage | What is still open | What was tried | What the user decided |
|---|---|---|---|
| {{#}} | {{issue}} | {{round 1, round 2}} | {{fix by hand / accept / drop}} |

## Example: an illustrative research summary

| # | Stage | Output (file) | Gate that must pass | Verified by | Round (max 2) | Status |
|---|---|---|---|---|---|---|
| 1 | Read sources | `findings.md` | Every finding has a file reference | Python (count rows without a reference) | 1 | passed |
| 2 | Draft | `draft.md` | Length, sentence length, banned phrases within limits | Python (`check_numbers.py`) | 2 | passed |
| 3 | Content check | `check-report.md` | Every finding matches a passage in its source | Mid-size Claude model, then the manager | 1 | passed |
| 4 | Final summary | `summary.md` | The user says yes | User | 0 | waiting for user |
