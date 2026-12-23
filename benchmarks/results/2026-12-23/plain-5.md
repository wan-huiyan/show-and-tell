<!-- cases: 09-search-ranking, 10-demand-forecast -->
## Task 1

The summary has three claims the source doesn't support, and it drops an important qualification.

1. **"Most of our shoppers will get better results": wrong.**
   - One-word queries are about 55% of live traffic, and on those the new ranking did worse (better on 31, worse on 44).
   - The 500 test queries deliberately over-sample long queries, so the overall result doesn't represent live traffic.
   - Even within the test set, only 212 of 500 (about 42%) were better.
2. **"Pushes us close to our speed limit": not supported.** The source says the extra 40 ms is within the 300 ms total limit. It doesn't say how close the total comes to that limit.
3. **"It should also lift sales": not supported.** This was an offline judgement and says nothing yet about whether shoppers buy more.
4. **Missing:** 192 queries showed no real difference, and the wins were mostly on long queries (4 words or more). The source also recommends testing long queries **only**.

**Suggested rewrite:**
> We had two people blind-judge the top 5 results from a new search ranking and the current one on 500 past searches. The new one was better on 212, worse on 96 and about the same on 192. Most wins were on searches of 4 words or more, which the test over-sampled on purpose. On one-word searches, about 55% of live traffic, it did worse (better on 31, worse on 44). It adds about 40 ms, which is within our 300 ms limit. We don't yet know whether it affects sales. We recommend a live test on long searches only.

## Task 2

The accuracy figures are right, but two claims are wrong and the stock-out figure is overstated.

1. **"That holds for promotions too": wrong, it is the reverse.** In the 5 promotion weeks, the model's error was 46% against 33% for the spreadsheet. Planners add promotion knowledge by hand that the model doesn't have.
2. **"Across all our products": wrong.** Seasonal products launched less than a year ago (about 15% of product lines) were left out.
3. **"It would have cut stock-outs by 18%": overstated.** The source gives a simulated estimate of 10 to 18%, and the summary quotes only the top end. The simulation also assumed orders followed the forecast exactly, but in practice planners override orders.

The other claims match the source.

**Suggested rewrite:**
> Replayed on the past 26 weeks, our new forecast was more accurate than the spreadsheet: average error fell from 28% to 21%, and it was better in 19 of the weeks. Promotion weeks are the exception (46% error against 33% for the spreadsheet). The comparison leaves out seasonal products launched less than a year ago (about 15% of product lines). A simulation suggests it could have cut stock-outs by 10 to 18% if orders had followed the forecast exactly, though in practice planners override them. We have not used it for any real orders. We suggest running both side by side for eight weeks.
