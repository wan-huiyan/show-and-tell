# Benchmark: does the fact-verifier beat "please double-check this"?

**Status: not run yet. There are no results, and nothing here shows that the verifier does better.**

Ten short source and summary pairs. **All are invented**: no real product, company or data.
The summaries carry 30 planted slips (`answer-key.json`): claims that overstate, understate,
swap or invent something, and material facts left out. They also carry 20 traps, which are
sentences that look suspicious but are faithful, so a checker that flags everything does not win.

```bash
python3 benchmarks/validate.py   # the key still matches the cases
python3 benchmarks/run.py        # 10 model calls; costs money
```

## Pass mark, fixed before the first run

The verifier **wins** if it catches at least 4 more of the 30 slips than the plain prompt and
flags at most 2 more traps. Anything else is a tie or a loss.

## Limits of this test

- The person who planted the slips had read the verifier's checklist.
- Short, invented texts. Real reports are longer and messier.
- One run per case, two cases per call, one model.
- The slips are scored by reading the replies; the scorer can see which checker wrote each.
