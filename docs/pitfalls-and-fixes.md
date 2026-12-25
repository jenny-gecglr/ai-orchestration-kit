# Pitfalls and fixes

Each entry is a rule the setup now follows. It is written in the same order every time: the situation, what to do, and why. Every entry teaches something you can reuse in any kind of work.

[Back to the README](../README.md)

## Parallel agent limits

**Situation:** you want several reading jobs on the same agent at once.
**What to do:** run at most 2 at a time, start them 20 to 30 seconds apart, and give every job its own output file name.
**Why:** when seven jobs were started together on Gemini through `agy`, they raced each other at sign-in and came back empty.
**Guide:** [06. Parallel work and its limits](../guides/06-parallel-work-and-its-limits.md)

## One tool's claim is not trusted alone

**Situation:** a tool reports something that a decision depends on.
**What to do:** measure it a second way before you rely on it, and prefer a measurement over another opinion.
**Why:** an analysis tool reported music and sound effects in a file; an audio measurement showed there were none.
**Guide:** [03. Verification](../guides/03-verification.md)

## Long inputs are cut into pieces

**Situation:** one input is very large: a long recording, a long document, a big folder.
**What to do:** cut it into pieces and send the pieces, with a timeout long enough for one piece.
**Why:** a single 21-minute media piece timed out; pieces of about 4 minutes 20 seconds finished, each in about 3 to 10 minutes.
**Guide:** [06. Parallel work and its limits](../guides/06-parallel-work-and-its-limits.md)

## Timeouts fit the job

**Situation:** a reading job works on images or long pieces.
**What to do:** set the print timeout to at least 300 seconds for image work and 600 seconds for long pieces.
**Why:** these jobs need more time than a short default allows.
**Guide:** [06. Parallel work and its limits](../guides/06-parallel-work-and-its-limits.md)

## Real references, not text alone

**Situation:** an output must match something real: an object, a document, a technical drawing.
**What to do:** give real references (drawings, manuals, photographs), keep a source for every part, and flag any part that has no source instead of inventing it.
**Why:** objects generated from a text description alone did not match the real manual.
**Guide:** [03. Verification](../guides/03-verification.md), and the [3D object set example](../examples/3d-object-set-worked-example.md)

## One trial before the whole set

**Situation:** you are about to make many similar outputs.
**What to do:** study the best example of the style first, scope the complete set at the start, then make one trial item and wait for approval before the rest. The full story is in the [3D object set example](../examples/3d-object-set-worked-example.md).
**Why:** a set started before the reference style was studied was not what was wanted.
**Guide:** [05. Gates and human approval](../guides/05-gates-and-human-approval.md)

## Do not regenerate forever

**Situation:** one part of an output keeps coming out weak.
**What to do:** leave that part unused and show what you have.
**Why:** each new attempt costs time and credits without a better result.
**Guide:** [05. Gates and human approval](../guides/05-gates-and-human-approval.md)

## Check which model actually answered

**Situation:** a tool can run more than one model.
**What to do:** check on every run which model was used. For Gemini image generation, the author checks for the label "Creating your image with Nano Banana 3" each time.
**Why:** the model in use is not always the one you expect.
**Guide:** [01. The manager and the team](../guides/01-the-manager-and-the-team.md)

## Verify the clipboard when sessions share it

**Situation:** a prompt is pasted into a browser tool through the clipboard while other sessions run on the same computer.
**What to do:** read the clipboard back and compare it with the intended text before pasting.
**Why:** another session can overwrite a shared clipboard.
**Guide:** [06. Parallel work and its limits](../guides/06-parallel-work-and-its-limits.md)

## A silent sub-agent is replaced

**Situation:** a sub-agent gives no output.
**What to do:** after 3 minutes, give the same job to another agent in parallel and keep the first answer that passes the checks.
**Why:** waiting on a silent job blocks every stage after it.
**Guide:** [04. Choosing the model per stage](../guides/04-choosing-the-model-per-stage-and-controlling-cost.md)

## Searching the web goes to a cheap member first

**Situation:** a job needs sources, facts, dates, objects or photos from the web.
**What to do:** send every web search, deep searches included, to Gemini through `agy` first. The manager opens the addresses it returns, checks them briefly and writes up the result. It uses its own web search only when Gemini finds nothing. Never give the large model the job of hunting for sources or photos. Search wording never contains private material.
**Why:** the author finds Google's search better for this, the search itself runs outside the main session so only the short result comes back, and deep hunts on the large model used up its limit on work a cheaper member can do.
**Guide:** [04. Choosing the model per stage](../guides/04-choosing-the-model-per-stage-and-controlling-cost.md), [08. Reading and research pipeline](../guides/08-reading-and-research-pipeline.md)

## Instructions and checker change together

**Situation:** a rule changes.
**What to do:** change the instruction file and its Python checker in the same job, then run the checker's self-test.
**Why:** a checker that lags behind keeps passing drafts that break the new rule.
**Guide:** [02. Delegating with a brief](../guides/02-delegating-with-a-brief.md)

## Hand over before the context is full

**Situation:** the conversation's context window is about 25 percent full (the level for a 1 million token window), or the job is finished.
**What to do:** stop new work, write and check the handoff note, let the smallest model draft the summary, verify it, and continue in a new conversation.
**Why:** a crowded context makes a session slow and forgetful.
**Guide:** [07. Memory and handing over](../guides/07-memory-and-handing-over-to-a-new-conversation.md)
