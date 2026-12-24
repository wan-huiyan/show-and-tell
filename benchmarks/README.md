# Benchmark: does the fact-verifier beat "please double-check this"?

**Result, 23 December 2026: a tie. The verifier did not beat the plain prompt.**

A second test on 24 December 2026, with ten real public documents and the 2.6.0 wording, was [also a tie](public-documents/).

The run below used the prompt as it was on 23 December, before 2.6.0 changed its wording so that it can check any summary. The prompts that were sent are saved in `results/`.

| Checker | Slips caught, of 32 | Harmless sentences flagged, of 20 |
|---|---|---|
| "Please double-check this summary against its source" | 32 | 3 |
| The skill's fact-verifier | 32 | 5 or 6 (the two scorers differ on one) |

Both found everything, so these cases are too easy to separate the two. The verifier marked more
sentences that were fine, mostly as low severity. Its replies were also about twice as long.
Prompts, replies and both score sheets are in [`results/2026-12-23/`](results/2026-12-23/).

Ten short source and summary pairs. **All are invented**: no real product, company or data.
The summaries carry 32 planted slips (`answer-key.json`): claims that overstate, understate,
swap or invent something, and material facts left out. They also carry 20 traps, which are
sentences that look suspicious but are faithful, so a checker that flags everything does not win.

```bash
python3 benchmarks/validate.py   # the key still matches the cases
python3 benchmarks/run.py        # 10 model calls; costs money
```

## Pass mark, fixed before the first run

The verifier **wins** if it catches at least 4 more of the 32 slips than the plain prompt and
flags at most 2 more traps. Anything else is a tie or a loss.

## Limits of this test

- The person who planted the slips had read the verifier's checklist.
- Short, invented texts. Real reports are longer and messier.
- One run per case, two cases per call, one model.
- Two scorers (Claude Opus) read the replies separately. They were not told which checker wrote which,
  but the verifier's tables give it away.
- The replies came from Claude Sonnet subagents inside Claude Code, not from `run.py`: each read its prompt
  from a file, and the author's own Claude Code instructions were loaded in all ten. A run with `run.py` may differ.
