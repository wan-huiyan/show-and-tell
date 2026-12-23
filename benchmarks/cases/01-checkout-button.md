# Case 01: checkout button test (invented)

## Source

Test: new "Pay now" button on the checkout page, 14 to 27 March. Visitors were split at random, half to the old button and half to the new one.

Results
- Desktop (31,200 visitors): completed orders 4.10% old, 4.55% new. Difference +0.45 points, 95% interval +0.02 to +0.88.
- Mobile (44,800 visitors): completed orders 2.31% old, 2.34% new. Difference +0.03 points, 95% interval -0.25 to +0.31. No detectable effect.
- Average order value did not change in either group.
- Payment errors did not rise with the new button.
- Support tickets about checkout: 41 old, 58 new. The counts are small and we have not read the tickets yet.

Caveats
- The test ran during a spring sale in its second week. We do not know whether the desktop effect holds at normal prices.
- The desktop interval only just excludes zero.

Recommendation: ship on desktop, rerun on mobile after the sale.

## Summary

We tried a new "Pay now" button for two weeks, with visitors split at random. On desktop, the new button lifted completed orders from 4.10% to 4.55%, so we now know it works there. It helped on mobile too, though less. People spent about the same per order, and support tickets about checkout went up from 41 to 58 because the new button confuses people. We suggest putting it live on desktop and testing mobile again after the sale.
