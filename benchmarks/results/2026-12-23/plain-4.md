<!-- cases: 07-crash-fix, 08-send-time -->
## Task 1

The summary has several errors and should not go out as written.

| Summary says | Source says | Problem |
|---|---|---|
| "The fix is now out to everyone on Android" | It went to 20% of Android users. 100% is planned for Thursday if the rate stays below 0.6%. | **False.** This is the most serious error. |
| "crashes are back to normal" | The fixed group was at 0.5% after 48 hours, against 0.4% before 5.2. Users still on 5.2 were at 2.0%. | **False for Android users overall.** Only the fixed group is close to normal. |
| "People who were hit lost their posts" | Some users reported losing a half-written post. Only unsaved text was lost; saved drafts were not. | **Badly overstated.** |
| "We think the cause is..." | The cause was confirmed by reproducing it. | Understated. |
| "made the app crash... more often for users" | Only Android was affected, not iOS. | The platform is missing. The rates are also per session, not per user. |
| Nothing | No data yet from low-memory devices. | An important open question is missing. |

"About five times more often" and "about a quarter as often" both match the figures.

**Corrected summary:**
Release 5.2 raised the Android crash rate from 0.4% to 2.1% of sessions, about five times higher. iOS was not affected. We reproduced the cause: opening the camera while the app was restoring from the background crashed on Android 12 and older, which about 30% of our Android users have. We sent a fix (5.2.1) to 20% of Android users on Monday. After 48 hours their crash rate was 0.5%, against 2.0% for users still on 5.2. We don't yet have data from low-memory devices. Some users reported losing unsaved text in half-written posts; saved drafts were not lost. We plan to release the fix to everyone on Thursday if the rate stays below 0.6%.

## Task 2

The main conclusion is wrong: the test does not prove that personalised timing raises clicks.

| Summary says | Source says | Problem |
|---|---|---|
| "proves the idea works" | The difference is 0.4 points, with a 95% interval of -0.1 to 0.9. No effect cannot be ruled out. | **False.** |
| "we can't be certain how big the gain is" | We can't be certain there is a gain at all. | **Misstates the uncertainty.** |
| "Opens jumped from 31% to 36%" | One large mail provider opens messages automatically, inflating open counts in both groups. | The caveat is missing, so the open rates look more reliable than they are. |
| "The boost came from recently active readers" | The gain was concentrated in readers who had clicked in the previous 90 days. Others clicked at 0.6% in both groups. | Broadly right, but "active" should be defined, and the gain itself is uncertain. |
| Nothing | Unsubscribes were 41 with personalised timing and 63 with the fixed time. | A relevant result is missing. |

The three days of work matches, though it is an estimate.

**Corrected summary:**
For four weeks, 20,000 readers were randomly split between receiving the newsletter at their usual reading hour and at the old time (Tuesday 09:00). The click rate was 3.8% with personalised timing and 3.4% with the fixed time. The 95% interval for the difference (-0.1 to 0.9 points) includes zero, so we can't rule out no effect. Open rates were 36% against 31%, but automatic opening by one large mail provider inflates these counts. The click gain was concentrated in readers who had clicked in the previous 90 days; other readers clicked at 0.6% in both groups. Unsubscribes were lower with personalised timing (41 against 63). The scheduling change is estimated at three days of work.
