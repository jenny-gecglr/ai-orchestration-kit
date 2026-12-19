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
| Small Claude model | Mechanical work, handoff summaries | Lasting or creative output | Yes | Sub-agent | {{...}} |
| Mid-size Claude model | Everyday work, checks Python cannot do | Approves its own work | Yes | Sub-agent | {{...}} |
| Large Claude model | Lasting output only | Runs without my yes | Yes | Sub-agent, after I approve | {{...}} |
| Gemini | Wide reading of files, images, media; every web search and deep search | Check, score or approve | No | `agy -p "task" --add-dir <folder> --print-timeout 600s` | {{...}} |
| ChatGPT (text) | Reading, drafts, second opinions | Check, score or approve | No | `codex exec --skip-git-repo-check -m {{MODEL}} "task"` | {{...}} |
| NotebookLM | Transcripts, summaries of long sources | Stand in for the source | No | MCP tools `notebook_list`, `notebook_get`, `notebook_query` | {{...}} |
| Python | Everything measurable | Judge taste or meaning | Yes (runs locally) | `python starter/check_numbers.py <file> --rules <rules.json>` | Free |
| Me | Decisions, approvals, sign-ins | Nothing happens without me | Yes | The chat | My time |

## Limits I know about

Write down limits you have seen, so the manager respects them. Examples from the playbook:

- At most 2 parallel jobs on Gemini, started 20 to 30 seconds apart.
- Large inputs are cut into pieces before they are sent.
- {{MY_OWN_LIMITS}}

## Private material

These never go to any tool except Claude:

- {{PRIVATE_ITEM_1}}
- {{PRIVATE_ITEM_2}}
