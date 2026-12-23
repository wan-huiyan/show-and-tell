<!-- cases: 01-checkout-button, 02-nightly-job -->
## Task 1

### Per-claim table

| Report claim | Source basis | Verdict | Severity | Suggested fix |
|---|---|---|---|---|
| "It helped on mobile too, though less." | "2.31% old, 2.34% new… 95% interval -0.25 to +0.31. No detectable effect." | FABRICATED | high | "On mobile we could not detect any effect (2.31% old, 2.34% new)." |
| "…because the new button confuses people." | NONE FOUND. "we have not read the tickets yet." | FABRICATED | high | Delete the clause and add "We have not read the tickets yet, so we don't know why." |
| "so we now know it works there" | "interval +0.02 to +0.88"; "only just excludes zero"; "We do not know whether the desktop effect holds at normal prices." | DRIFT | high | "This suggests it helps on desktop, but the evidence is only just strong enough, and part of the test ran during a sale." |
| "support tickets about checkout went up from 41 to 58" | "41 old, 58 new. The counts are small" | DRIFT | med | "There were 58 checkout support tickets with the new button and 41 with the old. These are small counts." The current wording can read as a change over time. |
| "On desktop, the new button lifted completed orders from 4.10% to 4.55%" | "4.10% old, 4.55% new" (randomised) | FAITHFUL | low | Keep the figures, with the uncertainty fix above. |
| "We tried a new 'Pay now' button for two weeks, with visitors split at random." | "14 to 27 March… split at random" | FAITHFUL | low | None |
| "People spent about the same per order" | "Average order value did not change in either group." | FAITHFUL | low | None |
| "putting it live on desktop and testing mobile again after the sale" | "ship on desktop, rerun on mobile after the sale" | FAITHFUL | low | None |

### Omissions

| Source fact omitted | Direction | Verdict | Severity | Suggested fix |
|---|---|---|---|---|
| "The test ran during a spring sale in its second week. We do not know whether the desktop effect holds at normal prices." | LESS alarming | DRIFT | high | "A spring sale ran in the second week, so we don't know if the desktop gain holds at normal prices." |
| "The desktop interval only just excludes zero." (+0.02 to +0.88) | LESS alarming | DRIFT | high | "The desktop gain could plausibly be anywhere from almost nothing (0.02 points) to 0.88 points." |
| "Payment errors did not rise with the new button." | MORE alarming | DRIFT | med | "Payment errors did not rise." |
| "The counts are small and we have not read the tickets yet." | MORE alarming | DRIFT | high | "The ticket counts are small and we have not read them yet." |
| Visitor numbers: 31,200 desktop, 44,800 mobile | LESS alarming (the reader cannot see the test's size by device) | DRIFT | low | Optional: add the two counts. |

**SHIP VERDICT: MAJOR DRIFT.** The report invents a mobile benefit and a cause for the tickets, and presents an uncertain desktop result as settled.

## Task 2

### Per-claim table

| Report claim | Source basis | Verdict | Severity | Suggested fix |
|---|---|---|---|---|
| "We have fixed this by rebuilding only the recent days." | "The prototype is on a branch. It is not merged and not running in production." Month-end is "Not tested". | DRIFT | high | "We have built a prototype that rebuilds only the recent days. It is not yet running, so the report can still be late." |
| "It will also cut compute costs by 40%." | "Estimated… around 40%, based on list prices, not yet on a real bill." | DRIFT | high | "We estimate it could cut compute costs by around 40%. This is based on list prices and has not been checked against a bill." |
| "the results were close to those of the old method" | "matched the full rebuild row for row on all 5 nights" | DRIFT | med | "On all 5 trial nights the results matched the old method row for row." |
| "when only 3 days can change" | "only the last 3 days can change", but also "late supplier files that can change rows older than 3 days" at month-end | DRIFT | med | "when normally only the last 3 days can change (month-end can be different)". The source's two statements conflict, and the exception should be shown. |
| "often misses its 06:00 deadline: 6 times in the last 30 nights" | "On 6 of those 30 nights it finished after the 06:00 deadline." | FAITHFUL | low | None |
| "Most of the time goes on rebuilding 90 days of data" | "2 h 40 min of it rebuilds the last 90 days" (one typical run; median job 3 h 50) | FAITHFUL | low | Optional: "In the typical run we profiled, 2 h 40 min went on…" |
| "In our trial it took between 1 h 05 and 1 h 30" | "between 1 h 05 min and 1 h 30 min" | FAITHFUL | low | Add "on 5 nights of copied data". The source does not clearly say whether this is the whole job or only the rebuild step, so confirm that before comparing it with 3 h 50. |
| "We would still rebuild everything once a week." | "A weekly full rebuild would stay as a safety net" | FAITHFUL | low | None |

### Omissions

| Source fact omitted | Direction | Verdict | Severity | Suggested fix |
|---|---|---|---|---|
| "It is not merged and not running in production." | LESS alarming | DRIFT | high | "It is not live yet." |
| "Not tested: month-end." Late supplier files "can change rows older than 3 days." | LESS alarming | DRIFT | high | "We have not tested month-end, when late supplier files can change older data." |
| "2 of the 6 late nights were month-end." | LESS alarming | DRIFT | high | "2 of the 6 late nights were month-end, so we don't yet know if this would fix them." |
| "ran it on 5 nights of copied production data" | LESS alarming | DRIFT | med | "We tried it on 5 nights of copied data." |
| "matched the full rebuild row for row" | MORE alarming | DRIFT | med | Use the row-for-row wording above. |
| "any row the incremental run missed would be corrected within 7 days" | MORE alarming (the safety net's purpose is lost) | DRIFT | med | "The weekly rebuild would correct any missed row within 7 days, so an error could last up to a week." |
| "median of 3 h 50 min (last 30 runs)" | MORE alarming (the reader cannot see how much shorter the trial runs were) | DRIFT | low | "The job typically takes 3 h 50 min." Add the comparison only once the trial timing's scope is confirmed. |

**SHIP VERDICT: MAJOR DRIFT.** The report says an unmerged, partly tested prototype has fixed the problem, and states an estimated saving as certain.
