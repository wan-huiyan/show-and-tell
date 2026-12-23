# Case 06: storage bill (invented)

## Source

Monthly file storage cost rose from 2,400 to 3,900 dollars between January and June.

Where the growth is: raw upload logs account for about 70% of the increase. They are kept forever. Customer documents account for about 10% and video previews for the rest.

Proposal: move raw logs older than 90 days to the cold storage tier. At list prices this would save about 900 dollars a month. Retrieval from the cold tier costs money and takes up to 12 hours. In the last year logs older than 90 days were read 3 times, all for security investigations. The security team has agreed that a 12-hour wait is acceptable.

Nothing would be deleted. Legal has not yet confirmed how long we must keep the logs, so deletion is not proposed.

A one-off transfer fee of about 300 dollars applies.

Customer documents are not affected.

## Summary

Our storage bill grew from 2,400 to 3,900 dollars a month, and the old upload logs are the whole reason. We want to move logs older than 90 days into cheaper cold storage, which would save about 900 dollars a month at list prices. Nothing gets deleted. The catch: getting an old log back can take up to 12 hours and costs a fee. We rarely need them: 3 times a week or less.
