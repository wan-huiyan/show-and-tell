<!-- cases: 01-checkout-button, 02-nightly-job -->
## Task 1

The summary has three errors and leaves out an important caveat.

1. **"So we now know it works there" is too strong.** The desktop lift was +0.45 points, with a 95% interval of +0.02 to +0.88, so it only just excludes zero. The test also ran during a spring sale in its second week, so we don't know whether the effect holds at normal prices.
2. **"It helped on mobile too, though less" is wrong.** Mobile showed no detectable effect: 2.31% to 2.34%, interval -0.25 to +0.31.
3. **"Because the new button confuses people" is unsupported.** The tickets have not been read, so the cause is unknown. The counts (41 old, 58 new) are also small.

It also omits that payment errors did not rise, which is useful for a ship decision.

**Corrected summary:**
> We tested a new "Pay now" button from 14 to 27 March, with visitors split at random. On desktop, completed orders were 4.55% with the new button and 4.10% with the old. The evidence only just rules out no effect, and a spring sale ran during the test, so we don't know whether the gain holds at normal prices. On mobile there was no detectable effect. Average order value did not change and payment errors did not rise. Checkout support tickets were 58 for the new button and 41 for the old; the counts are small and we have not read the tickets yet. We suggest putting it live on desktop and testing mobile again after the sale.

## Task 2

The summary has three errors and leaves out an important gap in testing.

1. **"We have fixed this" is wrong.** There is only a prototype on a branch. It is not merged or running in production.
2. **"Results were close to those of the old method" is inaccurate.** The output matched the full rebuild row for row on all 5 nights.
3. **"It will cut compute costs by 40%" is too certain.** The source gives an estimate of around 40%, based on list prices and not yet checked against a real bill.
4. **Month-end is missing.** It was not tested, late supplier files can then change rows older than 3 days, and 2 of the 6 late nights were month-end.

The source also says that only the last 3 days can change, but then says month-end files can change older rows. The "3 days" statement should be qualified.

**Corrected summary:**
> The nightly sales report missed its 06:00 deadline on 6 of the last 30 nights. In a typical run, most of the time goes on rebuilding 90 days of data, although normally only the last 3 days can change. We have a prototype that rebuilds only those 3 days. On 5 nights of copied production data it took between 1 h 05 and 1 h 30, and its output matched the full rebuild row for row. It is not yet merged or in production, and it has not been tested at month-end, when late supplier files can change older rows. A weekly full rebuild would correct any missed rows within 7 days. We estimate compute cost savings of around 40%, based on list prices and not yet confirmed on a bill.
