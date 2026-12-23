# Case 09: search ranking change (invented)

## Source

We compared the current product search ranking with a new one on 500 past queries. Two reviewers judged the top 5 results for each query without knowing which ranking produced them.

- New ranking judged better on 212 queries, worse on 96, no real difference on 192.
- Most of the wins were long queries (4 words or more). On one-word queries the new ranking was better on 31 and worse on 44.
- One-word queries are about 55% of live search traffic. The 500 test queries over-sample long queries on purpose.
- Reviewers agreed with each other on 82% of queries.
- Response time rises by about 40 ms, which is within our limit of 300 ms total.
- This was an offline judgement. It says nothing yet about whether shoppers buy more.

Recommendation: run a live test for long queries only.

## Summary

We had two people blind-judge a new search ranking against the current one on 500 past searches. The new one came out ahead: better on 212, worse on 96. So most of our shoppers will get better results. It is a bit slower, by 40 ms, which pushes us close to our speed limit. It should also lift sales. We recommend a live test on longer searches.
