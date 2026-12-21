#!/usr/bin/env python3
"""List the latest Claude Code and Codex CLI sessions of one project folder (read only).

Run it at the start of a session, so the tool you open next can see what was
discussed in the other one, even when nobody wrote a handoff note.

Usage:
    python starter/recent_sessions.py --project <folder> [--days 7] [--count 3] [--long]

It reads the session files both tools keep in your home folder (~/.claude and
~/.codex). Those file layouts are internal to the tools and can change.
It sees this computer only, not web or mobile chats.
A session whose title, requests or answers mention a sensitive word is listed
without its text. Injected system blocks are neither printed nor scanned.
Exit code: 0 on success, 2 when the project folder does not exist.
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import sys

HOME = os.path.expanduser("~")
# Add the words of your own private topics here.
SENSITIVE = r"password|passport|salary|budget|debt|api[ _-]?key|secret|token="
SKIP = ("<", "# AGENTS.md", "Caveat:", "[Request interrupted")


def rows(path):
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if isinstance(row, dict):
                yield row


def text_of(content):
    if isinstance(content, str):
        return content.strip()
    parts = [b.get("text") or "" for b in content or [] if isinstance(b, dict)
             and b.get("type") in ("text", "input_text", "output_text")]
    return "\n".join(parts).strip()


def inside(cwd, project):
    if not cwd:
        return False
    cwd = os.path.normcase(os.path.realpath(cwd))
    return cwd == project or cwd.startswith(os.path.join(project, ""))


def claude_session(path, project):
    asked, answers, title, cwd = [], [], "", ""
    for row in rows(path):
        cwd = cwd or row.get("cwd", "")
        title = row.get("customTitle") or row.get("aiTitle") or title
        if (row.get("type") not in ("user", "assistant") or row.get("isSidechain")
                or row.get("isMeta") or row.get("isCompactSummary")):
            continue
        text = text_of((row.get("message") or {}).get("content"))
        if not text or text.startswith(SKIP):
            continue
        if row["type"] == "user":
            asked.append(text)
        else:
            answers.append(text)
    return (title, asked, answers) if asked and inside(cwd, project) else None


def codex_session(path, project, names):
    asked, answers, ident, matched = [], [], "", False
    for row in rows(path):
        payload = row.get("payload") or {}
        if row.get("type") == "session_meta":
            # A dict as source marks a sub agent session.
            if isinstance(payload.get("source"), dict) or not inside(payload.get("cwd"), project):
                return None
            ident, matched = payload.get("id", ""), True
        elif row.get("type") == "response_item" and payload.get("type") == "message":
            text = text_of(payload.get("content"))
            if not text or text.startswith(SKIP):
                continue
            if payload.get("role") == "user":
                asked.append(text)
            elif payload.get("role") == "assistant":
                answers.append(text)
    return (names.get(ident) or "", asked, answers) if matched and asked else None


def short(text, limit):
    text = " ".join(text.split())
    return text if len(text) <= limit else text[:limit].rstrip() + "..."


def main():
    parser = argparse.ArgumentParser(description="List recent Claude Code and Codex sessions.")
    parser.add_argument("--project", default=".", help="project folder (default: current folder)")
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--count", type=int, default=3, help="sessions shown per tool")
    parser.add_argument("--long", action="store_true", help="last request, last answer, file path")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if not os.path.isdir(args.project):
        print("Input error: project folder not found: " + args.project)
        return 2
    project = os.path.normcase(os.path.realpath(args.project))
    since = dt.datetime.now().timestamp() - args.days * 86400
    sensitive = re.compile(SENSITIVE, re.I)

    names = {}
    index = os.path.join(HOME, ".codex", "session_index.jsonl")
    if os.path.isfile(index):
        names = {r.get("id"): r.get("thread_name", "") for r in rows(index)}

    found = [("Claude", p) for p in glob.glob(os.path.join(HOME, ".claude", "projects", "*", "*.jsonl"))]
    found += [("Codex", p) for p in glob.glob(os.path.join(HOME, ".codex", "sessions", "**", "*.jsonl"), recursive=True)]
    found = sorted(((os.path.getmtime(p), tool, p) for tool, p in found), reverse=True)

    shown = {"Claude": 0, "Codex": 0}  # each tool gets its own quota
    for modified, tool, path in found:
        if modified < since:
            break
        if shown[tool] >= args.count:
            continue
        session = (claude_session(path, project) if tool == "Claude"
                   else codex_session(path, project, names))
        if not session:
            continue
        title, asked, answers = session
        answer = answers[-1] if answers else ""
        shown[tool] += 1
        stamp = dt.datetime.fromtimestamp(modified).strftime("%Y-%m-%d %H:%M")
        if sensitive.search(" ".join([title] + asked + answers)):
            summary = "(sensitive word found, text not printed)"
        else:
            summary = short(title or asked[0], 60)
            if args.long:
                summary += ("\n   last request: " + short(asked[-1], 160)
                            + "\n   last answer : " + (short(answer, 300) or "(no written answer)")
                            + "\n   file        : " + path)
        print(f"{stamp} | {tool} | {summary}")
    if not shown["Claude"] and not shown["Codex"]:
        print("No sessions found for this folder in the chosen period.")
    elif not args.long:
        print("Details: --long")
    return 0


if __name__ == "__main__":
    sys.exit(main())
