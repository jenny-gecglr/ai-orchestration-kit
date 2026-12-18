"""A first Python checker you adapt to your own rules.

Python measures, models do not: this script reads a text file and a small
JSON rules file, prints the raw numbers, then one PASS or FAIL line per rule.
Rules that are missing from the JSON are skipped, so you can start with one
rule and add more later.

Supported rules (all optional):
  min_words, max_words          word count limits
  max_chars                     character limit (for titles, listings, ...)
  max_sentence_words            longest sentence allowed
  max_repeat_4gram              most times one 4-word sequence may appear
  banned                        list of phrases that must not appear
  required                      list of phrases that must appear
  max_lines_without_source      most lines allowed that lack the source marker
  source_marker                 the marker, for example "[source:"

Usage:
  python starter/check_numbers.py draft.txt --rules starter/rules.example.json
  python starter/check_numbers.py --print-example-rules
  python starter/check_numbers.py --selftest

Exit codes: 0 all rules pass, 1 a rule does not pass, 2 input problem.
Standard library only, no network.
"""

import argparse
import json
import re
import sys
from collections import Counter

EXAMPLE_RULES = {
    "min_words": 50,
    "max_words": 1500,
    "max_sentence_words": 30,
    "max_repeat_4gram": 2,
    "banned": ["let's dive in", "in today's world"],
    "required": [],
}


def words_of(text):
    return re.findall(r"[A-Za-z0-9']+", text.lower())


def sentences_of(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p for p in parts if re.search(r"\w", p)]


def measure(text, rules):
    """Return (numbers, results). results is a list of (passed, label)."""
    words = words_of(text)
    sentences = sentences_of(text)
    lengths = [len(words_of(s)) for s in sentences]
    longest = max(lengths) if lengths else 0
    grams = Counter(tuple(words[i:i + 4]) for i in range(len(words) - 3))
    gram, gram_count = grams.most_common(1)[0] if grams else ((), 0)
    low = text.lower()

    numbers = {
        "words": len(words),
        "characters": len(text.strip()),
        "sentences": len(sentences),
        "longest sentence (words)": longest,
        "most repeated 4-gram": f"\"{' '.join(gram)}\" x{gram_count}",
    }
    results = []
    if "min_words" in rules:
        results.append((len(words) >= rules["min_words"],
                        f"words {len(words)} >= {rules['min_words']}"))
    if "max_words" in rules:
        results.append((len(words) <= rules["max_words"],
                        f"words {len(words)} <= {rules['max_words']}"))
    if "max_chars" in rules:
        n = len(text.strip())
        results.append((n <= rules["max_chars"], f"characters {n} <= {rules['max_chars']}"))
    if "max_sentence_words" in rules:
        results.append((longest <= rules["max_sentence_words"],
                        f"longest sentence {longest} <= {rules['max_sentence_words']} words"))
    if "max_repeat_4gram" in rules:
        results.append((gram_count <= rules["max_repeat_4gram"],
                        f"most repeated 4-gram x{gram_count} <= {rules['max_repeat_4gram']}"))
    for phrase in rules.get("banned", []):
        n = low.count(phrase.lower())
        results.append((n == 0, f"banned \"{phrase}\" found x{n}"))
    for phrase in rules.get("required", []):
        n = low.count(phrase.lower())
        results.append((n > 0, f"required \"{phrase}\" found x{n}"))
    if "max_lines_without_source" in rules:
        marker = rules.get("source_marker", "[source:")
        lines = [l for l in text.splitlines() if l.strip().startswith(("-", "*"))]
        missing = [l for l in lines if marker not in l]
        numbers["list lines without source"] = len(missing)
        results.append((len(missing) <= rules["max_lines_without_source"],
                        f"list lines without \"{marker}\" {len(missing)} <= "
                        f"{rules['max_lines_without_source']}"))
    return numbers, results


def selftest():
    good = "One short sentence here. Another short sentence follows it. [source: a.txt]"
    bad = "Let's dive in. " + "the same four words " * 4
    checks = [
        (measure(good, {"max_sentence_words": 10})[1][0][0] is True, "short sentence passes"),
        (measure(bad, {"banned": ["let's dive in"]})[1][0][0] is False, "banned phrase found"),
        (measure(bad, {"max_repeat_4gram": 2})[1][0][0] is False, "repetition found"),
        (measure(good, {"required": ["source"]})[1][0][0] is True, "required phrase found"),
        (measure("- a [source: x]\n- b", {"max_lines_without_source": 0})[1][0][0] is False,
         "line without source found"),
        (measure("", {})[1] == [], "no rules, no results"),
    ]
    for ok, label in checks:
        print(("ok   " if ok else "FAIL ") + label)
    failed = sum(1 for ok, _ in checks if not ok)
    print(f"SELFTEST {'OK' if not failed else 'FAILED'} {len(checks) - failed}/{len(checks)}")
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(description="Measure a text file against a JSON rules file.")
    ap.add_argument("file", nargs="?", help="UTF-8 text file to check")
    ap.add_argument("--rules", help="JSON rules file (see --print-example-rules)")
    ap.add_argument("--print-example-rules", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.print_example_rules:
        print(json.dumps(EXAMPLE_RULES, indent=2))
        return 0
    if args.selftest:
        return selftest()
    if not args.file or not args.rules:
        print("INPUT PROBLEM: give a text file and --rules FILE")
        return 2
    try:
        with open(args.file, encoding="utf-8") as fh:
            text = fh.read()
        with open(args.rules, encoding="utf-8") as fh:
            rules = json.load(fh)
        if not isinstance(rules, dict):
            raise ValueError("the rules file must hold a JSON object")
    except (OSError, ValueError) as exc:
        print(f"INPUT PROBLEM: {exc}")
        return 2

    numbers, results = measure(text, rules)
    print(f"file: {args.file}")
    for key, value in numbers.items():
        print(f"{key}: {value}")
    print()
    for ok, label in results:
        print(("PASS " if ok else "FAIL ") + label)
    failed = sum(1 for ok, _ in results if not ok)
    print(f"RESULT: {len(results) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
