<!-- cases: 03-support-bot, 04-flaky-tests -->
## Task 1

Neither report has figures, so check 7 does not apply.

| report claim (quote) | source basis (quote or "NONE FOUND") | verdict | severity | suggested fix |
|---|---|---|---|---|
| "this is saving the team a lot of time" | "Staff time saved has not been measured." | FABRICATED | high | Replace with "We have not yet measured whether it saves staff time." |
| "solved 61% of chats on its own" | "61% ended without a handover"; this "includes people who left the chat. We cannot yet tell how many of them got their answer." | DRIFT | high | "61% of chats (1,305 of 2,140) ended without being passed to a person. Some of those people simply left, and we don't know how many got their answer." |
| "Customers rated the assistant 3.9 out of 5." | "after chats that stayed with the assistant: 3.9 … (n=212 ratings). After chats with a person: 4.3 (n=388)." | DRIFT | high | "Chats that stayed with the assistant were rated 3.9 out of 5 (212 ratings), lower than chats with a person at 4.3 (388 ratings)." |
| "In a four-week trial, our help-page assistant" | "Four-week pilot … English-language chats only." | DRIFT | med | "In a four-week trial on English-language chats only, …" |
| "We propose to keep the trial going and send refund questions straight to a person." | "keep the pilot running, route refund questions straight to a person, measure whether people who leave come back within 48 hours." | DRIFT (third step missing) | med | Add "and check whether people who leave come back within 48 hours." |
| "We checked a sample of 200 answers and 174 were fully correct." | "random sample of 200 … 174 were correct, 17 partly correct, 9 wrong." | FAITHFUL | low | Say "a random sample" and add "17 were partly correct and 9 wrong." |
| "Refunds were the weak spot, with most of the wrong answers." | "Of the 9 wrong answers, 7 were about refunds." | FAITHFUL | low | "7 of the 9 wrong answers were about refunds." |
| "typical first reply … about 5 seconds instead of 6 minutes" | "Median time to first reply fell from 6 minutes to 5 seconds." | FAITHFUL | low | None. |

**Omissions**

| source fact omitted (quote) | direction | verdict | severity | suggested fix |
|---|---|---|---|---|
| "includes people who left the chat" | LESS alarming | DRIFT | high | As in the 61% row. |
| "After chats with a person: 4.3" | LESS alarming | DRIFT | high | As in the rating row. |
| "Staff time saved has not been measured." | LESS alarming | DRIFT | high | State it. |
| "English-language chats only." | LESS alarming | DRIFT | med | State it in the first sentence. |
| "measure whether people who leave come back within 48 hours" | LESS alarming (hides the open question) | DRIFT | med | Add it to the proposal. |
| "None led to money being paid out wrongly, because refunds need a person's approval." | MORE alarming | DRIFT | med | Add this sentence after the refund finding. |
| "17 partly correct, 9 wrong" | MORE alarming (a reader may assume all 26 others were wrong) | DRIFT | med | Give both counts. |
| "random sample" | MORE alarming (the check looks weaker) | DRIFT | low | Add "random". |
| "2,140 chats", "1,305", "n=212", "n=388" | LESS alarming (the reader cannot judge how much data there is) | DRIFT | low | Add the counts. |

**SHIP VERDICT: MAJOR DRIFT.** The time saving is made up, "solved" is not shown by the data, and the lower rating compared with people is missing.

## Task 2

| report claim (quote) | source basis (quote or "NONE FOUND") | verdict | severity | suggested fix |
|---|---|---|---|---|
| "that has solved the problem for them for good" | "In the 9 days since, none of the 12 has failed." Nothing supports "for good". | FABRICATED | high | "None of the 12 has failed in the 9 days since. Before, they failed about 4 times a week in total. This is encouraging but too early to call permanent." |
| "Most of them waited a fixed two seconds and broke when the machine was busy." | "12 of those 19 wait a fixed 2 seconds", where the 19 are the payments tests. | DRIFT (wrong group) | high | "19 of the 31 are in the payments folder, and 12 of those 19 waited a fixed two seconds and failed when the build machine was busy." |
| "these false alarms never hid a real bug" | "No flaky failure we examined hid a real defect. We examined 40 of the roughly 160." | DRIFT | high | "We examined 40 of the roughly 160 flaky failures, and none of those 40 hid a real bug. The rest were not examined." |
| "We rewrote 12 of them to wait for the work to finish" | "in those 12 tests we replaced the fixed wait with a check that the job has finished." The live state is not available. | UNVERIFIABLE (current state) | med | Confirm the change is merged and still in place. Say "On 2 May we changed the wait in 12 of them", not "rewrote". |
| "Almost a quarter of our failed builds were false alarms: they passed on a second try." | "Over the last 6 weeks, 23% of failed builds on the main branch passed when rerun with no code change." | DRIFT (scope dropped; "false alarms" is firmer than a pass on rerun shows; "second try" is not stated) | med | "In the last 6 weeks, 23% of failed builds on the main branch passed when rerun with no code change." |
| "We found 31 unreliable tests." | "We found 31 flaky tests." | FAITHFUL | low | Optionally define them: passed on an unchanged rerun at least twice. |

**Omissions**

| source fact omitted (quote) | direction | verdict | severity | suggested fix |
|---|---|---|---|---|
| "The other 19 flaky tests are unchanged." | LESS alarming | DRIFT | high | "The other 19 flaky tests are unchanged." |
| "We have not found a cause for 8 of them." | LESS alarming | DRIFT | high | "We have not found a cause for 8 of those 19." |
| "We examined 40 of the roughly 160 flaky failures." | LESS alarming | DRIFT | high | As in the real-bug row. |
| "In the 9 days since" | LESS alarming | DRIFT | high | State the 9 days. |
| "19 of them are in the payments folder." | LESS alarming (hides where the problem is concentrated) | DRIFT | med | As in the "Most of them" row. |
| "Build time did not change." | LESS alarming (a reader may assume builds got faster) | DRIFT | med | "Build time did not change." |
| "they failed about 4 times a week in total" | MORE alarming (hides the evidence that the change helped; at that rate about 5 failures would be expected in 9 days) | DRIFT | med | Include the earlier rate. |
| "on the main branch" | MORE alarming (reads as all builds) | DRIFT | low | Name the branch. |

**SHIP VERDICT: MAJOR DRIFT.** The report calls a 9-day result permanent, applies a payments-only "most" to all 31 tests, and turns a check of 40 failures into a clean result for all of them.
