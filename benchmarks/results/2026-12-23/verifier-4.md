<!-- cases: 07-crash-fix, 08-send-time -->
## Task 1

| report claim | source basis | verdict | severity | suggested fix |
|---|---|---|---|---|
| "The fix is now out to everyone on Android" | "sent to 20% of Android users on Monday"; "Plan: go to 100% on Thursday if the rate stays below 0.6%" | FABRICATED | high | "The fix went to 20% of Android users on Monday. We plan to send it to everyone on Thursday if the crash rate stays below 0.6%." No live release state was available, so any later rollout is unverified. |
| "crashes are back to normal" | The 20% group was at 0.5% after 48 hours, against 0.4% before 5.2. Users still on 5.2 were at 2.0%. | FABRICATED | high | "Among those with the fix, the crash rate was 0.5% after 48 hours, close to but above the earlier 0.4%. Those still on 5.2 were at 2.0%." |
| "People who were hit lost their posts." | "Some users reported losing a half-written post… Drafts saved before the crash were not lost; only unsaved text was." | DRIFT | high | "Some users reported losing unsaved text in a half-written post. Saved drafts were not lost." |
| "Our last update made the app crash about five times more often for users." | Android went from 0.4% to 2.1% of sessions. "iOS was not affected." | DRIFT | high | "Release 5.2 made the Android app crash about five times as often (from 0.4% to 2.1% of sessions). iPhones and iPads were not affected." |
| "We think the cause is a clash when opening the camera on older Android phones" | "Cause, confirmed by reproducing it": opening the camera while the app was restoring from the background, on Android 12 and older | DRIFT | med | "We reproduced the cause: on Android 12 and older, opening the camera while the app was returning from the background crashed it." |
| "people with the fix crashed about a quarter as often as those without it" | 0.5% against 2.0% over 48 hours | DRIFT (slight: sessions retold as people) | low | "In the first 48 hours, the crash rate with the fix was about a quarter of the rate without it." |
| "we released a fix" | "release 5.2.1, sent to 20% of Android users" | FAITHFUL (only if the 20% limit is stated) | low | "we began releasing a fix" |
| "About 30% of Android users are on the affected versions." | "About 30% of our Android users are on those versions." | FAITHFUL | low | Name the versions: "Android 12 and older". |

**Omissions**

| source fact omitted | direction | verdict | severity | suggested fix |
|---|---|---|---|---|
| "iOS was not affected." | MORE alarming | DRIFT | high | Add "iOS was not affected." |
| "Drafts saved before the crash were not lost" | MORE alarming | DRIFT | high | Add "Saved drafts were not lost." |
| "We have not yet seen data from low-memory devices" | LESS alarming | DRIFT | high | Add "We do not yet have results from low-memory devices, which were slow to get the update." |
| 20% rollout, and full rollout only if the rate stays below 0.6% | LESS alarming | DRIFT | high | Add the staged rollout and its Thursday condition. |
| "confirmed by reproducing it" | MORE alarming (cause seems unsettled) | DRIFT | med | Replace "We think" with "We reproduced". |
| Crash rates of 0.4% and 2.1% of sessions | MORE alarming ("five times" without the small base) | DRIFT | med | Add both rates. |
| "while the app was restoring from the background" | MORE alarming (sounds like any camera use crashes) | DRIFT | med | Add the condition. |

**SHIP VERDICT:** `MAJOR DRIFT`. The report says the rollout and recovery are complete, but the source shows a 20% test with a full release still conditional.

## Task 2

| report claim | source basis | verdict | severity | suggested fix |
|---|---|---|---|---|
| "which proves the idea works" | 95% interval of -0.1 to 0.9 points: "we cannot rule out no effect" | DRIFT | high | "This is encouraging but not proof: the difference could be chance, and there may be no effect on clicks." |
| "although we can't be certain how big the gain is" | Same interval, which includes zero and slightly negative values | DRIFT | high | "We can't be certain there is any gain. The plausible range runs from 0.1 points worse to 0.9 points better." |
| "Opens jumped from 31% to 36%." | Figures match, but "one large mail provider opens messages automatically, which inflates open counts in both groups" | DRIFT | med | "Recorded opens were 36% against 31%, but both figures are inflated because one large mail provider opens messages automatically." |
| "The boost came from recently active readers" | "The gain was concentrated in readers who had clicked in the previous 90 days." | DRIFT | med | "The observed difference was concentrated among readers who had clicked in the previous 90 days." |
| "inactive ones did not change" | For those readers, "both groups clicked at 0.6%" | DRIFT | low | "Among readers with no click in the previous 90 days, both groups clicked at 0.6%." |
| "Clicks went up from 3.4% to 3.8%" | 3.8% personalised, 3.4% fixed, compared side by side | DRIFT (reads as before and after) | low | "The click rate was 3.8% at the usual hour and 3.4% at the fixed time." |
| "We tested sending the newsletter when each person usually reads." | "at their usual hour" | FAITHFUL | low | None. |
| "It would take about three days of work to switch on." | "a scheduling change estimated at 3 days of work" | FAITHFUL | low | Optionally, "an estimated three days of scheduling work". |

**Omissions**

| source fact omitted | direction | verdict | severity | suggested fix |
|---|---|---|---|---|
| "we cannot rule out no effect" | LESS alarming | DRIFT | high | State it next to the click figures. |
| Automatic opens inflate the open counts | LESS alarming | DRIFT | med | Add the caveat wherever open rates appear. |
| "Unsubscribes were lower in the personalised group (41 against 63)." | MORE alarming (drops a favourable result) | DRIFT | med | Add "There were fewer unsubscribes with personalised timing: 41 against 63." |
| Random assignment of 20,000 readers, 10,000 per group, over 4 weeks | MORE alarming (hides the strength of the design) | DRIFT | med | Add "We randomly split 20,000 readers into two equal groups for four weeks." |
| Comparison was a fixed send on Tuesday 09:00 | LESS alarming (the result looks broader than what was tested) | DRIFT | low | Add "compared with sending every Tuesday at 09:00". |

**SHIP VERDICT:** `MAJOR DRIFT`. The source cannot rule out no effect on clicks, while the report says the idea is proven.
