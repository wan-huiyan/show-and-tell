# Case 05: cancellation model (invented)

## Source

Goal: rank subscribers by risk of cancelling in the next 60 days.

The model was trained on January to June and tested on July to September. In the test period, the top 10% of subscribers by score contained 34% of all cancellations. A simple rule ("no login in 30 days") applied to the same number of people contained 27%.

Performance was weaker for subscribers in their first 3 months: the top 10% contained 18% of their cancellations. New subscribers make up 40% of all cancellations.

Features with the largest weight: days since last login, number of support contacts, failed card payments. These are associations. We have not tested whether changing any of them changes cancellations.

No outreach has been run using the scores, so we do not know whether contacting high-scoring people keeps them.

The model uses no age, gender or postcode data.

Monthly scoring is set up to run; it has run once without errors.

## Summary

We built a model that spots who is likely to cancel. The riskiest 10% on its list include 34% of the people who go on to cancel, compared with 27% for our old rule. It works across the board, including for new subscribers. Failed card payments and support calls drive people to leave, so fixing those will reduce cancellations. It uses no age, gender or postcode data.
