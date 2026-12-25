# My team

Fill in one row per tool you actually have. Delete the example rows you do not use. The manager reads this file at the start of every session, so keep it short and true.

How to fill it in:

- **Reads or does:** the work this member is good at and allowed to do.
- **Never does:** the line it must not cross. For every tool except Python and you, "check, score or approve" belongs here.
- **Private material allowed?** Only Claude should say yes.
- **How it is called:** the exact command or tool name, so the manager does not have to guess.
- **Cost level:** your own plain words (free, included in my plan, paid per use). Write what is true for your plans.

| Member | Reads or does | Never does | Private material allowed? | How it is called | Cost level |
|---|---|---|---|---|---|
| Claude Code (manager) | Splits jobs, writes briefs, tracks gates, final check against the source | Decides for me; spends, publishes or deletes without asking | Yes | This session | {{MY_CLAUDE_PLAN}} |
| Small Claude model | Mechanical work, handoff summaries; takes over reading when Gemini is silent or the material is private | Lasting or creative output | Yes | Sub-agent | {{...}} |
| Mid-size Claude model | Everyday work, code included, checks Python cannot do | Approves its own work or the large model's work | Yes | Sub-agent | {{...}} |
| Large Claude model | Lasting output only; a separate session checks it | Runs without my yes; checks work it wrote itself | Yes | Sub-agent, after I approve | {{...}} |
| Gemini | Wide reading of files, images, media; summaries and first drafts; every web search and deep search | Check, score or approve | No | `agy -p "task" --add-dir <folder> --print-timeout 600s` | {{...}} |
| ChatGPT (images) | Images and covers from a brief and reference images | Check, score or approve | No | ChatGPT in Chrome | {{...}} |
| ChatGPT through Codex | Design work, idea lists for titles or cover text, ideas or a second opinion on a written script (a text, not code), a second research pass when the Gemini result is not good enough | Read files in bulk, summarize or write first drafts; read or write code (only exception: a technical job when Claude's usage limit is not enough, after I say yes to that job); check, score or approve | No | `codex exec --skip-git-repo-check -m {{MODEL}} "task"` | {{...}} |
| NotebookLM | Transcripts, summaries of long sources | Stand in for the source | No | MCP tools `notebook_list`, `notebook_get`, `notebook_query` | {{...}} |
| Python | Everything measurable | Judge taste or meaning | Yes (runs locally) | `python starter/check_numbers.py <file> --rules <rules.json>` | Free |
| Me | Decisions, approvals, sign-ins | Nothing happens without me | Yes | The chat | My time |

## Limits I know about

Write down limits you have seen, so the manager respects them. Examples from the playbook:

- At most 2 parallel jobs on Gemini, started 20 to 30 seconds apart.
- In the author's plan, images and Codex draw from the same usage limit, so it is saved for images and design.
- Large inputs are cut into pieces before they are sent.
- {{MY_OWN_LIMITS}}

## Private material

These never go to any tool except Claude:

- {{PRIVATE_ITEM_1}}
- {{PRIVATE_ITEM_2}}
