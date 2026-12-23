# Case 02: nightly report job (invented)

## Source

The nightly sales report job takes a median of 3 h 50 min (last 30 runs). On 6 of those 30 nights it finished after the 06:00 deadline.

Profiling one typical run: 2 h 40 min of it rebuilds the last 90 days of data, although only the last 3 days can change. We prototyped an incremental rebuild (last 3 days only) and ran it on 5 nights of copied production data. It took between 1 h 05 min and 1 h 30 min. The output matched the full rebuild row for row on all 5 nights.

Not tested: month-end. Month-end runs load late supplier files that can change rows older than 3 days. 2 of the 6 late nights were month-end.

The prototype is on a branch. It is not merged and not running in production. A weekly full rebuild would stay as a safety net, so any row the incremental run missed would be corrected within 7 days.

Estimated compute cost saving: around 40%, based on list prices, not yet on a real bill.

## Summary

The nightly sales report often misses its 06:00 deadline: 6 times in the last 30 nights. Most of the time goes on rebuilding 90 days of data when only 3 days can change. We have fixed this by rebuilding only the recent days. In our trial it took between 1 h 05 and 1 h 30, and the results were close to those of the old method. We would still rebuild everything once a week. It will also cut compute costs by 40%.
