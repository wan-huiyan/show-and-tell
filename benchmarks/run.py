#!/usr/bin/env python3
"""Run the two checkers over the ten cases with `claude -p`, and save every prompt and reply.

    python3 benchmarks/run.py            # 10 calls: 5 per checker, two cases per call

Both checkers get the same model, the same system prompt, the same two cases per call, no
tools, no settings files and an empty working folder, so neither can read the answer key.
This costs money. Exit 0 = all calls saved, 2 = a call failed or could not be made.
"""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

from validate import load, main as validate

HERE = pathlib.Path(__file__).resolve().parent
MODEL = "sonnet"
PER_CALL = 2
TIMEOUT = int(os.environ.get("BENCHMARK_TIMEOUT", "300"))  # seconds per call
PLAIN = """Please double-check this summary against its source.

SOURCE:
{source}

SUMMARY:
{summary}"""


def verifier_prompt(source, summary):
    """The dispatch prompt the skill ships, with its blanks filled in."""
    body = (HERE.parent / "references" / "fact-verifier.md").read_text(encoding="utf-8")
    body = body[body.index("You are an adversarial fact-checker."):]
    for marker, value in (("**SOURCE", source), ("**REPORT", summary), ("**WHERE THE REAL STATE", "Not available.")):
        start = body.index("<<<", body.index(marker))
        end = body.index(">>>", start) + 3
        body = body[:start] + value + body[end:]
    return body


def batch(prompts):
    head = f"Below are {len(prompts)} separate, unrelated tasks. Do each one on its own, under a heading with its number.\n\n"
    return head + "\n\n".join(f"===== TASK {i} =====\n{p}" for i, p in enumerate(prompts, 1))


def main():
    if not shutil.which("claude"):
        print("could not run: the claude command is not installed")
        return 2
    if validate() != 0:
        print("could not run: fix the cases and the answer key first")
        return 2
    _, cases = load()
    names = sorted(cases)
    arms = {"plain": lambda s, r: PLAIN.format(source=s, summary=r), "verifier": verifier_prompt}
    out = HERE / "results"
    out.mkdir(exist_ok=True)
    env = {k: v for k, v in os.environ.items() if k not in ("CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT")}
    with tempfile.TemporaryDirectory() as empty:
        for arm, make in arms.items():
            for i in range(0, len(names), PER_CALL):
                group = names[i:i + PER_CALL]
                stem = f"{arm}-{i // PER_CALL + 1}"
                if (out / f"{stem}.json").exists():
                    continue
                prompt = batch([make(*cases[n]) for n in group])
                (out / f"{stem}.prompt.txt").write_text(prompt + "\n", encoding="utf-8")
                try:
                    reply = subprocess.run(
                        ["claude", "-p", "--model", MODEL, "--effort", "medium",
                         "--system-prompt", "You are a helpful assistant.", "--tools", "",
                         "--setting-sources", "", "--strict-mcp-config", "--disable-slash-commands",
                         "--no-session-persistence", "--output-format", "json"],
                        input=prompt, capture_output=True, text=True, cwd=empty, env=env, timeout=TIMEOUT)
                except (OSError, subprocess.TimeoutExpired) as error:
                    print(f"{stem}: failed: {type(error).__name__}, no reply saved")
                    return 2
                try:
                    data = json.loads(reply.stdout)
                    assert reply.returncode == 0 and not data.get("is_error") and data.get("result", "").strip()
                except (ValueError, AssertionError):
                    try:
                        why = json.loads(reply.stdout)["result"]
                    except (ValueError, KeyError, TypeError):
                        why = reply.stdout or reply.stderr
                    print(f"{stem}: failed (exit {reply.returncode}): {str(why)[:400]}")
                    return 2
                usage = data.get("usage", {})
                record = {"cases": group, "models": sorted(data.get("modelUsage", {})),
                          "input_tokens": sum(usage.get(k, 0) for k in
                                              ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")),
                          "output_tokens": usage.get("output_tokens"), "cost_usd": data.get("total_cost_usd")}
                (out / f"{stem}.md").write_text(data["result"].strip() + "\n", encoding="utf-8")
                (out / f"{stem}.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
                print(stem, json.dumps(record))
    return 0


if __name__ == "__main__":
    sys.exit(main())
