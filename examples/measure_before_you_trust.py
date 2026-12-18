"""Measure a text file before you trust anyone's opinion of it.

A small example of rule 3 of the playbook: everything that can be measured
is measured by code, not judged by a model. The script reads one UTF-8 text
file and prints raw numbers first, then one PASS or FAIL line per check.

Checks:
  * word count within --min-words and --max-words
  * longest sentence not longer than --max-sentence-words
  * the most repeated 4-word sequence (4-gram) appears at most --max-repeat times
  * no banned phrase appears (from --banned and/or a JSON list in --banned-file)

Standard library only, no network. Exit code 0 when every check passes,
1 when any check fails, 2 on an input error.

Example:
  python examples/measure_before_you_trust.py examples/sample.txt --banned "let's dive in"
"""

import argparse
import json
import re
import sys
from collections import Counter


def load_banned(phrases, banned_file):
    banned = [p for p in (phrases or []) if p.strip()]
    if banned_file:
        with open(banned_file, encoding="utf-8") as fh:
            data = json.load(fh)
        if not isinstance(data, list) or not all(isinstance(x, str) for x in data):
            raise ValueError("banned file must hold a JSON list of strings")
        banned.extend(data)
    return banned


def split_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p for p in parts if re.search(r"\w", p)]


def words_of(text):
    return re.findall(r"[A-Za-z0-9']+", text.lower())


def main():
    ap = argparse.ArgumentParser(description="Measure a text file and print PASS/FAIL lines.")
    ap.add_argument("file", help="UTF-8 text file to measure")
    ap.add_argument("--min-words", type=int, default=50)
    ap.add_argument("--max-words", type=int, default=1500)
    ap.add_argument("--max-sentence-words", type=int, default=30)
    ap.add_argument("--max-repeat", type=int, default=2,
                    help="most times one 4-word sequence may appear")
    ap.add_argument("--banned", nargs="*", default=[], help="banned phrases")
    ap.add_argument("--banned-file", help="JSON file with a list of banned phrases")
    args = ap.parse_args()

    try:
        with open(args.file, encoding="utf-8") as fh:
            text = fh.read()
        banned = load_banned(args.banned, args.banned_file)
    except (OSError, ValueError) as exc:
        print(f"INPUT ERROR: {exc}")
        return 2

    words = words_of(text)
    sentences = split_sentences(text)
    lengths = [len(words_of(s)) for s in sentences]
    longest = max(lengths) if lengths else 0
    average = sum(lengths) / len(lengths) if lengths else 0.0
    grams = Counter(tuple(words[i:i + 4]) for i in range(len(words) - 3))
    top_gram, top_count = (grams.most_common(1)[0] if grams else ((), 0))
    lowered = text.lower()
    hits = {p: lowered.count(p.lower()) for p in banned}
    hits = {p: n for p, n in hits.items() if n}

    print(f"file: {args.file}")
    print(f"words: {len(words)}")
    print(f"sentences: {len(sentences)}")
    print(f"average sentence length: {average:.1f} words")
    print(f"longest sentence: {longest} words")
    print(f"most repeated 4-gram: \"{' '.join(top_gram)}\" x{top_count}")
    print(f"banned phrases checked: {len(banned)}, found: {sum(hits.values())}")
    print()

    results = [
        (args.min_words <= len(words) <= args.max_words,
         f"word count {len(words)} within {args.min_words} to {args.max_words}"),
        (longest <= args.max_sentence_words,
         f"longest sentence {longest} <= {args.max_sentence_words} words"),
        (top_count <= args.max_repeat,
         f"most repeated 4-gram x{top_count} <= {args.max_repeat}"),
        (not hits,
         "no banned phrase" if not hits else
         "banned phrase found: " + ", ".join(f"\"{p}\" x{n}" for p, n in hits.items())),
    ]
    for ok, label in results:
        print(("PASS " if ok else "FAIL ") + label)
    failed = sum(1 for ok, _ in results if not ok)
    print(f"RESULT: {len(results) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
