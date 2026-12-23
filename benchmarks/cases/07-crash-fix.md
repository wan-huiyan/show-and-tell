# Case 07: app crash (invented)

## Source

Release 5.2 of the mobile app increased the crash rate on Android from 0.4% to 2.1% of sessions. iOS was not affected.

Cause, confirmed by reproducing it: opening the camera while the app was restoring from the background crashed on Android 12 and older. About 30% of our Android users are on those versions.

Fix: release 5.2.1, sent to 20% of Android users on Monday. In 48 hours the crash rate in that group was 0.5%, against 2.0% for users still on 5.2.

We have not yet seen data from low-memory devices, which were slow to receive the update.

Some users reported losing a half-written post when the app crashed. Drafts saved before the crash were not lost; only unsaved text was.

Plan: go to 100% on Thursday if the rate stays below 0.6%.

## Summary

Our last update made the app crash about five times more often for users. We think the cause is a clash when opening the camera on older Android phones, and we released a fix. In the first two days, people with the fix crashed about a quarter as often as those without it. The fix is now out to everyone on Android and crashes are back to normal. People who were hit lost their posts. About 30% of Android users are on the affected versions.
