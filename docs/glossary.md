# Glossary

Plain explanations of the terms used in this playbook, in alphabetical order.

[Back to the README](../README.md)

**Agent.** An AI model given a task and allowed to use tools, such as reading files or running commands, to finish it.

**`agy`.** The command line tool (Google's Antigravity CLI) the author uses to send work to Gemini, for example `agy -p "task" --add-dir <folder> --print-timeout 600s`.

**Batch.** Many similar outputs made in one go, such as a set of images or a folder of summaries.

**Brief.** The short written order the manager gives a sub-agent: goal, rule file, allowed inputs, output format, limits and report format. See [starter/agent-brief.md](../starter/agent-brief.md).

**Check code.** A script, usually Python, that measures something and prints PASS or FAIL. In this playbook, only check code can produce a checkmark.

**Claude Code.** Anthropic's command line tool in which Claude works on your computer. In this playbook it is the manager.

**`CLAUDE.md`.** A plain text file in a project folder that Claude Code reads at the start of every session. It holds the manager's standing instructions. See [starter/CLAUDE.md.template](../starter/CLAUDE.md.template).

**CLI.** Command line interface: a program you run by typing a command in a terminal instead of clicking in a window.

**Codex CLI.** OpenAI's command line tool for ChatGPT models, called with `codex exec`. In this playbook it is used for design work, idea lists, ideas or a second opinion on a written script (a text, not code) and a second research pass, not for reading files, code or checking.

**Context window.** The amount of text a model can keep in view at once in one conversation. When it fills up, the model becomes slower and starts to lose track of earlier details.

**Decisions file.** A plain file where every decision the manager makes on your behalf is written as one line with its reason, so you can review it later.

**Deterministic.** Giving the same result every time for the same input. Python checks are deterministic; model answers are not.

**Exit code.** A number a program returns when it ends. The scripts here return 0 when everything passes, 1 when something does not, and 2 when the input is missing or broken.

**ffmpeg.** A free command line tool for cutting, converting and measuring audio and video files.

**Gate.** A checkpoint at the end of a stage: a yes or no question that must be answered yes before the next stage starts.

**Hallucination.** A model stating something that sounds right but is not in the source or is not true.

**Handoff note.** A short file that carries a job from one conversation to the next: what is done, what is open, what waits for approval, decisions with reasons, files, and the next step. See [starter/handoff-note.md](../starter/handoff-note.md).

**Large, mid-size and small model.** The three sizes of Claude model used in this playbook. Small is cheapest and fastest, for mechanical work; mid-size is for everyday work and checks; large is the most capable and the most expensive, for writing lasting output and, in a separate session, checking it.

**Lasting output.** Work you will keep and reuse: a kit, a master prompt, final creative writing, repository text. The only kind of work the large model gets.

**Manager.** The main session that plans the job, writes briefs, tracks gates, checks results against the source and talks to you. In this playbook, Claude Code.

**Master prompt.** A long instruction file that holds all the rules for one kind of output and is reused every time.

**MCP.** Model Context Protocol: a standard way to plug an outside tool, such as NotebookLM, into Claude Code so Claude can call it directly.

**n-gram, 4-gram.** A sequence of n words in a row. The example script reports the most repeated 4-word sequence to catch repetitive writing.

**NotebookLM.** Google's tool for reading and answering questions about a set of sources. Used here for transcripts, summaries and long sources.

**Orchestration.** One manager splitting a job and handing each part to the member best suited for it, then putting the checked parts together.

**PASS and FAIL.** The two results a check line can have. FAIL lines are sent back to the producer as they are.

**Pipeline.** A fixed series of stages that a job always goes through, in order.

**Producer and checker.** The member that made an output, and the member that checks it. In this playbook they are never the same.

**Reference image.** An image attached to an image request so the result follows a real look, object or style instead of a text description alone.

**Round.** One pass of checking and fixing. Each piece of work gets at most two.

**Rule file.** A plain file of numbered rules for one kind of output. Every brief names one.

**Second brain.** The author's name for a set of plain markdown notes that hold decisions, rules and lessons, read by every new session.

**Self-test.** A small built-in test that a checker runs on itself to prove it still catches what it should, for example `python starter/check_numbers.py --selftest`.

**Stage.** One part of a job with one output.

**Sub-agent.** A helper model the manager starts for one task. It knows only what its brief says.

**Token.** The unit AI services count and charge for. Roughly, a token is a short piece of a word.

**Transcript.** The words spoken in a recording, written out. Kept verbatim and never retyped by a model.

**Unverified.** The label for any item that no check code and no comparison with the source has confirmed. It is shown to you, not hidden.

**Upscaling.** Making an image larger with a model that adds detail, for example from about 1K wide to 4K.
