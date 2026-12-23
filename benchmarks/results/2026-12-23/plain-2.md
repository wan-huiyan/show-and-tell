<!-- cases: 03-support-bot, 04-flaky-tests -->
## Task 1

The figures 61%, 174 of 200, 6 minutes to 5 seconds and 3.9 match the source, but some of the wording goes further than it does.

**Errors**
1. **"Solved 61% of chats on its own"** is not supported. 61% ended without a handover to a person, and that includes people who left. We don't yet know how many got their answer.
2. **"Saving the team a lot of time"** is not supported. Staff time saved has not been measured.

**Misleading omissions**
- The 3.9 rating lacks its comparison: chats with a person scored 4.3.
- The other 26 checked answers were 17 partly correct and 9 wrong.
- The pilot covered English-language chats only.
- The proposed next step also includes measuring whether people who leave come back within 48 hours. That is how the gap behind the 61% starts to get addressed.

**Suggested rewrite**
> In a four-week pilot on English-language chats, 61% of the 2,140 chats reaching our help-page assistant ended without a handover to a person. This includes people who left, so we don't yet know how many got their answer. In a random sample of 200 answers, 174 were correct, 17 partly correct and 9 wrong. Refunds accounted for 7 of the 9 wrong answers, though none led to a wrong payout because refunds need a person's approval. The median first reply fell from 6 minutes to 5 seconds. Staff time saved has not been measured. Customers rated assistant-only chats 3.9 out of 5 (212 ratings), compared with 4.3 for chats with a person (388 ratings). We propose to continue the pilot, send refund questions straight to a person, and measure whether people who leave come back within 48 hours.

## Task 2

**Errors**
1. **"Most of them waited a fixed two seconds"** is wrong. The source gives this for 12 of the 31 tests (39%). They are 12 of the 19 flaky tests in the payments folder.
2. **"Solved the problem for them for good"** is too strong. None of the 12 has failed in the 9 days since the 2 May change. That is encouraging, since at about 4 failures a week you would have expected about 5, but it doesn't show the fix is permanent.
3. **"These false alarms never hid a real bug"** overstates the check. Only 40 of the roughly 160 flaky failures were examined, and none of those 40 hid a real defect.

**Missing or imprecise**
- The 23% covers failed builds on the main branch over the last 6 weeks.
- The other 19 flaky tests are unchanged, and no cause has been found for 8 of them. Without this, a reader may think the problem is fixed.
- Build time did not change.

**Suggested rewrite**
> Over the last 6 weeks, 23% of failed builds on our main branch passed when rerun with no code change. We found 31 flaky tests (tests that did this at least twice). In 12 of them, all in the payments folder, we replaced a fixed two-second wait with a check that the background job had finished. None of the 12 has failed in the 9 days since the 2 May change, compared with about 4 failures a week in total before. The other 19 are unchanged, and we have not found a cause for 8 of them. We examined 40 of the roughly 160 flaky failures and none hid a real defect. Build time did not change.
