<!-- cases: 05-churn-model, 06-storage-cost -->
## Task 1

### Per-claim table

| report claim (quote) | source basis | verdict | severity | suggested fix |
|---|---|---|---|---|
| "so fixing those will reduce cancellations" | NONE FOUND. "We have not tested whether changing any of them changes cancellations." | FABRICATED | high | "We have not tested whether fixing any of these would reduce cancellations." |
| "It works across the board, including for new subscribers." | "Performance was weaker for subscribers in their first 3 months: the top 10% contained 18% of their cancellations." | DRIFT (reverses the finding) | high | "It works noticeably worse for people in their first 3 months: the top 10% included only 18% of their cancellations. New subscribers are 40% of all cancellations." |
| "Failed card payments and support calls drive people to leave" | "These are associations." | DRIFT (correlation told as cause) | high | "Time since last login, number of support contacts and failed card payments carry the most weight in the score. They go along with cancelling; we don't know that they cause it." |
| "support calls" | "number of support contacts" | DRIFT (contacts narrowed to calls) | low | "support contacts" |
| "our old rule" | "A simple rule ('no login in 30 days')". Nothing says it was ever in use. | UNVERIFIABLE | low | "a simple rule (no login in 30 days)" |
| "We built a model" (completion claim) | The source describes training, testing and one monthly run. The real state is not available. | UNVERIFIABLE (from the live state) | low | Keep only if someone confirms the model exists as described. |
| "that spots who is likely to cancel" | "rank subscribers by risk of cancelling in the next 60 days" | DRIFT (no time window, sounds more certain than a ranking) | med | "that ranks subscribers by their risk of cancelling in the next 60 days" |
| "The riskiest 10% on its list include 34% of the people who go on to cancel" | "In the test period, the top 10% ... contained 34% of all cancellations." | DRIFT (test period dropped) | low | "In a July to September test, the riskiest 10% included 34% of all cancellations" |
| "compared with 27% for our old rule" (the figure) | "applied to the same number of people contained 27%" | FAITHFUL | low | Add "applied to the same number of people". |
| "It uses no age, gender or postcode data." | "The model uses no age, gender or postcode data." | FAITHFUL | low | None |

### Omissions

| source fact omitted | direction | verdict | severity | suggested fix |
|---|---|---|---|---|
| "No outreach has been run ... we do not know whether contacting high-scoring people keeps them." | LESS alarming | DRIFT | high | "We have not contacted anyone using these scores, so we don't know whether doing so keeps them." |
| "Performance was weaker for subscribers in their first 3 months" (18%) | LESS alarming | DRIFT | high | As in the table above. |
| "New subscribers make up 40% of all cancellations." | LESS alarming | DRIFT | high | State it next to the 18%. |
| "We have not tested whether changing any of them changes cancellations." | LESS alarming | DRIFT | high | As in the first table row. |
| "days since last login" (one of the largest weights) | LESS alarming (makes payments and support look like the main things to fix) | DRIFT | med | Include it in the list of factors. |
| "in the next 60 days" | LESS alarming | DRIFT | med | Add the window. |
| "trained on January to June and tested on July to September" | LESS alarming | DRIFT | low | "tested on one three-month period, July to September" |
| "Monthly scoring is set up to run; it has run once without errors." | MORE alarming (drops a reassuring readiness fact) | DRIFT | low | "Monthly scoring is set up and has run once without errors." |
| "applied to the same number of people" | MORE alarming (the reader can't tell the comparison was like for like) | DRIFT | low | Add the phrase. |

**SHIP VERDICT: MAJOR DRIFT.** The report says the model works for new subscribers when it is weaker for them, and promises a reduction in cancellations that nothing has tested.

## Task 2

### Per-claim table

| report claim (quote) | source basis | verdict | severity | suggested fix |
|---|---|---|---|---|
| "3 times a week or less" | "In the last year logs older than 90 days were read 3 times" | DRIFT (wrong time unit; the upper limit implies about 156 a year, 52 times the real count) | high | "They were read 3 times in the last year, all for security investigations." |
| "the old upload logs are the whole reason" | "raw upload logs account for about 70% of the increase" | DRIFT (70% told as all; the 70% covers raw logs, not only old ones) | high | "Raw upload logs account for about 70% of the increase, video previews about 20% and customer documents about 10%." |
| "grew from 2,400 to 3,900 dollars a month" | "rose from 2,400 to 3,900 dollars between January and June" | FAITHFUL | low | Add "between January and June". |
| "move logs older than 90 days into cheaper cold storage" | "move raw logs older than 90 days to the cold storage tier" | FAITHFUL | low | None |
| "would save about 900 dollars a month at list prices" | "At list prices this would save about 900 dollars a month." | FAITHFUL | low | None |
| "Nothing gets deleted." | "Nothing would be deleted." | FAITHFUL | low | None |
| "getting an old log back can take up to 12 hours and costs a fee" | "Retrieval from the cold tier costs money and takes up to 12 hours." | FAITHFUL | low | None |
| "We rarely need them" | 3 reads in the last year | FAITHFUL | low | Keep, with the corrected count. |

### Omissions

| source fact omitted | direction | verdict | severity | suggested fix |
|---|---|---|---|---|
| "A one-off transfer fee of about 300 dollars applies." | LESS alarming | DRIFT | high | "Moving the logs costs about 300 dollars, once." |
| Video previews and customer documents make up the other 30% or so of the increase | LESS alarming (suggests this move deals with all the growth) | DRIFT | high | As in the table above. |
| "The security team has agreed that a 12-hour wait is acceptable." | MORE alarming | DRIFT | med | "The security team has agreed that a wait of up to 12 hours is acceptable." |
| "Customer documents are not affected." | MORE alarming | DRIFT | med | Add the sentence as written. |
| "all for security investigations" | LESS alarming (hides which work would have to wait) | DRIFT | low | Include it with the read count. |
| "They are kept forever." | LESS alarming (hides that the logs keep piling up) | DRIFT | low | "Raw logs are currently kept forever." |
| "Legal has not yet confirmed how long we must keep the logs, so deletion is not proposed." | LESS alarming (hides an open question) | DRIFT | low | Add the sentence. |

**SHIP VERDICT: MAJOR DRIFT.** The report gives the wrong explanation for the cost increase and the wrong time unit for how often old logs are read.
