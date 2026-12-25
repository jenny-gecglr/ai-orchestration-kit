# Token habits

Tokens are the units AI services count and charge for. Every word a model reads or writes costs tokens, and everything already in a conversation is part of what the model carries with it. These habits keep that number low. Each one is tied to a mechanism used throughout the playbook. No percentages are given, because the saving depends on your own jobs.

[Back to the README](../README.md)

## Reading

| Habit | Mechanism | Guide |
|---|---|---|
| Send wide reading to a cheap agent first, not to the main session | Cheap agents do the reading; the main session only does the final check against the source | [04](../guides/04-choosing-the-model-per-stage-and-controlling-cost.md) |
| Give readers only the files they need | The brief's "allowed inputs" field keeps everything else out | [02](../guides/02-delegating-with-a-brief.md) |
| Send web searches to Gemini first, not to the main session | The search runs outside your main conversation; only the short result comes back | [08](../guides/08-reading-and-research-pipeline.md) |
| Ask readers for findings with references, not long retellings | A short, fixed output format is cheaper to read and easy to check | [08](../guides/08-reading-and-research-pipeline.md) |
| Use NotebookLM for long sources and ask it set questions | The long source is read outside your main conversation | [08](../guides/08-reading-and-research-pipeline.md) |
| Cut large inputs into pieces | A piece that times out is lost work; small pieces finish | [06](../guides/06-parallel-work-and-its-limits.md) |

## Checking

| Habit | Mechanism | Guide |
|---|---|---|
| Never ask a model to count, compare lengths or look for missing files | Python does it exactly and for free | [03](../guides/03-verification.md) |
| Send back only the FAIL lines, not the whole draft with a long comment | The producer gets exactly what to fix | [03](../guides/03-verification.md) |
| Stop after two verification rounds | Endless fix and check loops spend tokens without converging | [03](../guides/03-verification.md) |
| Give the mid-size checker only the questions Python cannot answer | Its brief is short and its answer is short | [03](../guides/03-verification.md) |

## Instructions

| Habit | Mechanism | Guide |
|---|---|---|
| Keep rules in rule files and name the file in each brief | You do not explain the same rules again in every message | [02](../guides/02-delegating-with-a-brief.md) |
| Keep the manager's standing instructions in `CLAUDE.md` | They are read once per session, not retyped | [09](../guides/09-build-your-own-setup.md) |
| Keep the team table short and exact, with the real commands | The manager does not have to work out how to call a member | [01](../guides/01-the-manager-and-the-team.md) |
| When a rule changes, change the rule file and the checker together | No round of work is wasted on an outdated rule | [02](../guides/02-delegating-with-a-brief.md) |

## Model size

| Habit | Mechanism | Guide |
|---|---|---|
| Use the smallest model for mechanical work | Renaming, merging and formatting need no judgement | [04](../guides/04-choosing-the-model-per-stage-and-controlling-cost.md) |
| Use the mid-size model for everyday work and checks | Good judgement at a moderate price | [04](../guides/04-choosing-the-model-per-stage-and-controlling-cost.md) |
| Use the large model only for lasting output, after a yes | It touches only work you will keep and reuse | [04](../guides/04-choosing-the-model-per-stage-and-controlling-cost.md) |
| Let the smallest model draft handoff summaries | A handoff summary is mechanical work, not lasting output | [07](../guides/07-memory-and-handing-over-to-a-new-conversation.md) |

## Conversation length

| Habit | Mechanism | Guide |
|---|---|---|
| Hand over at about 25 percent context, or when the job is finished | Each conversation stays small; a full one grows slow and forgetful | [07](../guides/07-memory-and-handing-over-to-a-new-conversation.md) |
| Start each new conversation from the handoff note and the decisions file | The new session reads a short checked note instead of being told everything again | [07](../guides/07-memory-and-handing-over-to-a-new-conversation.md) |
| Write decisions down once, with the reason | The same question is not argued again in the next session | [07](../guides/07-memory-and-handing-over-to-a-new-conversation.md) |

## Waiting and repeating

| Habit | Mechanism | Guide |
|---|---|---|
| After 3 minutes without output, start the job on another agent | Nothing waits on a silent job | [06](../guides/06-parallel-work-and-its-limits.md) |
| Rerun only the missing pieces | Finished pieces are not paid for twice | [06](../guides/06-parallel-work-and-its-limits.md) |
| Make one trial item before a batch | A batch built on an unapproved style is not paid for twice | [05](../guides/05-gates-and-human-approval.md) |
| Leave a weak part unused instead of regenerating it forever | Each new attempt costs again without a better result | [05](../guides/05-gates-and-human-approval.md) |
