<!-- cases: 05-churn-model, 06-storage-cost -->
## Task 1

The two headline figures and the line about age, gender and postcode match the source. Two claims are wrong and need fixing before this goes out.

| Summary says | Source says |
|---|---|
| "It works across the board, including for new subscribers." | **Wrong.** Performance was weaker in the first 3 months: the top 10% contained only 18% of those subscribers' cancellations. New subscribers make up 40% of all cancellations, so this is a large gap. |
| "Failed card payments and support calls drive people to leave, so fixing those will reduce cancellations." | **Not supported.** These are associations, and nobody has tested whether changing them changes cancellations. The source also says "support contacts", not "calls", and lists days since last login as a feature with a large weight too. |

Missing context:
- The 34% and 27% come from a test on July to September, and the rule was applied to the same number of people.
- The model ranks risk of cancelling within the next 60 days.
- No outreach has been run, so we don't know whether contacting high-scoring people keeps them.

**Suggested rewrite:**

> We built a model that ranks subscribers by their risk of cancelling in the next 60 days. In a test on July to September, the riskiest 10% included 34% of all cancellations, compared with 27% for our old rule applied to the same number of people. It is weaker for subscribers in their first 3 months (18% of their cancellations), and new subscribers make up 40% of all cancellations. Days since last login, support contacts and failed card payments carry the most weight, but we haven't tested whether changing them changes cancellations. We also haven't run any outreach, so we don't know whether contacting high-risk people keeps them. The model uses no age, gender or postcode data. Monthly scoring is set up and has run once without errors.

## Task 2

The cost figures, the 900 dollar saving, the 12-hour wait and "nothing gets deleted" match the source. Two claims are wrong and one cost is missing.

| Summary says | Source says |
|---|---|
| "the old upload logs are the whole reason" | **Wrong.** Raw upload logs account for about 70% of the increase. Customer documents account for about 10% and video previews for about 20%. |
| "3 times a week or less" | **Wrong.** Logs older than 90 days were read 3 times in the last **year**, all for security investigations. |
| (not mentioned) | **Missing:** a one-off transfer fee of about 300 dollars. |

Also worth adding: the security team has accepted the 12-hour wait, customer documents are not affected, and deletion isn't proposed because Legal hasn't confirmed how long the logs must be kept.

**Suggested rewrite:**

> Our monthly storage cost rose from 2,400 to 3,900 dollars between January and June. About 70% of the increase is raw upload logs, which we keep forever; video previews are about 20% and customer documents about 10%. We propose moving raw logs older than 90 days to cold storage, saving about 900 dollars a month at list prices, after a one-off transfer fee of about 300 dollars. Getting a log back costs money and takes up to 12 hours, which the security team has accepted. Logs that old were read only 3 times in the last year, all for security investigations. Nothing would be deleted, since Legal hasn't yet confirmed how long we must keep the logs. Customer documents are not affected.
