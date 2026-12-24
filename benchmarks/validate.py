#!/usr/bin/env python3
"""Check that the answer key still matches the cases: validate.py [folder], this folder by default.

Exit 0 = every planted slip and trap quotes text that is really there.
Exit 1 = a mismatch. Exit 2 = could not check (nothing to read, or unreadable).
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load(folder=HERE):
    key = json.loads((folder / "answer-key.json").read_text(encoding="utf-8"))
    cases = {}
    for path in sorted((folder / "cases").glob("*.md")):
        body = path.read_text(encoding="utf-8")
        source, summary = body.split("\n## Source\n", 1)[1].split("\n## Summary\n", 1)
        cases[path.stem] = (source.strip(), summary.strip())
    return key, cases


def main(folder=HERE):
    try:
        return check(*load(folder))
    except (OSError, ValueError, IndexError, KeyError, TypeError, AttributeError) as error:
        print(f"could not check: {type(error).__name__}: {error}")
        return 2


def check(key, cases):
    if not cases or not key:
        print("could not check: no cases or an empty answer key")
        return 2
    problems, ids = [], set()
    if set(cases) != set(key):
        problems.append(f"cases and key differ: {sorted(set(cases) ^ set(key))}")
    for name in sorted(set(cases) & set(key)):
        source, summary = cases[name]
        if not source or not summary:
            problems.append(f"{name}: empty source or summary")
        if not key[name].get("slips"):
            problems.append(f"{name}: no planted slips")
        for item in key[name].get("slips", []) + key[name].get("traps", []):
            if item["id"] in ids:
                problems.append(f"{item['id']}: id used twice")
            ids.add(item["id"])
            if not item["source"] or item["source"] not in source:
                problems.append(f"{item['id']}: source quote not in the source")
            quote = item["summary"]
            if quote is None:
                if not item.get("type", "").startswith("omission"):
                    problems.append(f"{item['id']}: only an omission may have no summary quote")
            elif not quote or quote not in summary:
                problems.append(f"{item['id']}: summary quote not in the summary")
    for problem in problems:
        print("PROBLEM:", problem)
    slips = sum(len(v.get("slips", [])) for v in key.values())
    traps = sum(len(v.get("traps", [])) for v in key.values())
    print(f"{len(cases)} cases, {slips} planted slips, {traps} traps, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE))
