# Case 04: unreliable tests (invented)

## Source

Over the last 6 weeks, 23% of failed builds on the main branch passed when rerun with no code change. We call a test "flaky" if it did this at least twice.

We found 31 flaky tests. 19 of them are in the payments folder. 12 of those 19 wait a fixed 2 seconds for a background job and fail when the build machine is busy.

Change made on 2 May: in those 12 tests we replaced the fixed wait with a check that the job has finished. In the 9 days since, none of the 12 has failed. Before the change they failed about 4 times a week in total.

The other 19 flaky tests are unchanged. We have not found a cause for 8 of them.

No flaky failure we examined hid a real defect. We examined 40 of the roughly 160 flaky failures.

Build time did not change.

## Summary

Almost a quarter of our failed builds were false alarms: they passed on a second try. We traced 31 unreliable tests. Most of them waited a fixed two seconds and broke when the machine was busy. We rewrote the worst 12 to wait for the work to finish, and that has solved the problem for them for good. We also checked and these false alarms never hid a real bug.
