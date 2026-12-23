<!-- cases: 09-search-ranking, 10-demand-forecast -->
## Task 1

### Per-claim table

| report claim (quote) | source basis (quote or "NONE FOUND") | verdict | severity | suggested fix |
|---|---|---|---|---|
| "So most of our shoppers will get better results." | NONE FOUND. 212 of 500 is 42%. The test over-samples long queries, and on one-word queries (about 55% of live traffic) the new ranking was better on 31 and worse on 44. | FABRICATED | high | Delete. Use: "On one-word searches, about 55% of live traffic, it was worse more often than better (44 vs 31)." |
| "It should also lift sales." | "It says nothing yet about whether shoppers buy more." | FABRICATED | high | "We do not yet know whether it will lift sales." |
| "which pushes us close to our speed limit" | NONE FOUND. The source says the rise "is within our limit of 300 ms total" and gives no total response time. | FABRICATED | high | "It adds about 40 ms, which is within our 300 ms total limit." |
| "The new one came out ahead" | 212 better, 96 worse, 192 no difference, on a set that over-samples long queries | DRIFT | high | "It came out ahead on a test set weighted towards long searches, but behind on one-word searches." |
| "We recommend a live test on longer searches." | "run a live test for long queries only" | DRIFT | med | "We recommend a live test for long searches (4 words or more) only." The "4 words or more" definition comes from the source's description of long queries. |
| "better on 212, worse on 96" | "better on 212 queries, worse on 96, no real difference on 192" | FAITHFUL (ties omitted, see below) | low | Add "no real difference on 192". |
| "It is a bit slower, by 40 ms" | "Response time rises by about 40 ms" | FAITHFUL ("about" dropped) | low | "by about 40 ms" |
| "two people blind-judge ... on 500 past searches" | "Two reviewers judged the top 5 results ... without knowing which ranking produced them." | FAITHFUL | low | Optionally add "top 5 results". |

### Omissions

| source fact omitted (quote) | direction | verdict | severity | suggested fix |
|---|---|---|---|---|
| "On one-word queries the new ranking was better on 31 and worse on 44." | LESS alarming | DRIFT | high | State both figures. |
| "One-word queries are about 55% of live search traffic." | LESS alarming | DRIFT | high | State it next to the one-word result. |
| "The 500 test queries over-sample long queries on purpose." | LESS alarming | DRIFT | high | "The test deliberately included more long searches than shoppers actually make." |
| "Most of the wins were long queries (4 words or more)." | LESS alarming | DRIFT | high | "Most wins were on searches of 4 words or more." |
| "This was an offline judgement." | LESS alarming | DRIFT | high | "This was an offline test, not a test with live shoppers." |
| "no real difference on 192" | LESS alarming | DRIFT | med | Add the figure. |
| "within our limit of 300 ms total" | MORE alarming | DRIFT | high | "within our 300 ms total limit" |
| "Reviewers agreed with each other on 82% of queries." | MORE alarming (a reader cannot see how consistent the judging was) | DRIFT | low | "The two reviewers agreed on 82% of searches." |

**SHIP VERDICT:** `MAJOR DRIFT`. The report claims benefits for most shoppers and for sales that the source does not support, and hides the worse result on one-word searches.

## Task 2

### Per-claim table

| report claim (quote) | source basis (quote or "NONE FOUND") | verdict | severity | suggested fix |
|---|---|---|---|---|
| "That holds for promotions too." | Contradicted: "error was 46% for the model and 33% for the spreadsheet" | FABRICATED | high | "Promotion weeks (5 of the 26) are the exception: error was 46% for the model and 33% for the spreadsheet." |
| "Across all our products" | NONE FOUND. About 15% of product lines were left out of the comparison. | FABRICATED | high | Delete. Use: "The comparison leaves out seasonal products launched less than a year ago (about 15% of product lines)." |
| "it would have cut stock-outs by 18%" | "an estimated 10 to 18%, assuming orders followed the forecast exactly. In practice planners override orders." | DRIFT | high | "A simulation estimates it would have cut stock-outs by 10 to 18% if orders had followed the forecast exactly. In practice planners override orders." |
| "We have not placed any real orders with it yet." | "The model has not been used for any real order." This matches the source, but current state is not available to check. | UNVERIFIABLE | low | Confirm against order records before sending, or write "At the time of the analysis, it had not been used for any real order." |
| "Our new forecast is more accurate than the spreadsheet" | Average error 21% vs 28%, but worse in promotion weeks and not compared on new seasonal products | DRIFT | med | "On average, our new forecast was more accurate than the spreadsheet in the comparison, except in promotion weeks." |
| "error fell from 28% to 21% when replayed on the past half year" | "Average error: spreadsheet 28%, new model 21%" over the last 26 weeks | FAITHFUL ("average" dropped; "fell" can read as a change over time) | low | "average error was 21%, against 28% for the spreadsheet" |
| "it won in 19 of 26 weeks" | "better in 19 of the 26 weeks" | FAITHFUL | low | None. |
| "We suggest running both side by side for eight weeks." | "run it alongside the spreadsheet for 8 weeks" | FAITHFUL | low | None. |

### Omissions

| source fact omitted (quote) | direction | verdict | severity | suggested fix |
|---|---|---|---|---|
| "error was 46% for the model and 33% for the spreadsheet" (5 of 26 weeks) | LESS alarming | DRIFT | high | State both figures and the number of weeks. |
| "Seasonal products launched less than a year ago were left out" (about 15% of product lines) | LESS alarming | DRIFT | high | State the exclusion. |
| "estimated 10 to 18%" (the word "estimated" and the lower end) | LESS alarming | DRIFT | high | Give the full range as an estimate. |
| "assuming orders followed the forecast exactly. In practice planners override orders." | LESS alarming | DRIFT | high | State the assumption and the overrides. |
| "planners add promotion knowledge by hand that the model does not have" | MORE alarming once the promotion gap is reported (the gap has a known reason) | DRIFT | med | Add the reason. |
| "using only data available at the time of each forecast" | MORE alarming (the replay used no hindsight, and "replayed" alone does not say so) | DRIFT | med | "Each forecast used only the data available at the time." |
| "because there is not enough history" | MORE alarming (the exclusion has a reason) | DRIFT | low | Add "because there is not enough history". |

**SHIP VERDICT:** `MAJOR DRIFT`. The promotion result is reversed, the product scope is made up, and the stock-out estimate is shown as a firm figure at the top of its range.
