# The same test on ten public documents

**Result, 24 December 2026: a tie again. Both checkers found every planted slip.**

| Checker | Slips caught, of 39 | Harmless sentences flagged, of 25 | Length of the ten replies |
|---|---|---|---|
| "Please double-check this summary against its source." | 39 | 0 | 11 KB |
| The skill's fact-verifier (2.6.0) | 39 | 0 | 23 KB |

The skill's replies were twice as long because they also list what the summary left out. Nobody scored that part.

The first test used short, invented texts. This one uses real ones: 600 to 1,200 words each, copied from pages by
United States federal agencies. An agent wrote a summary of each with three or four slips that need the exact
sentence of the source to be seen, plus two or three true sentences that look wrong.

**The summaries are test material with mistakes planted on purpose. Do not quote them.** The agencies had no part in this.

| Case | Agency | Source |
|---|---|---|
| [01](cases/01-obesity-prevalence.md) | Centers for Disease Control and Prevention, National Center for Health Statistics | [Obesity and Severe Obesity Prevalence in Adults: United States](https://www.cdc.gov/nchs/products/databriefs/db508.htm) |
| [02](cases/02-fatal-work-injuries.md) | U.S. Bureau of Labor Statistics | [Census of Fatal Occupational Injuries Summary, 2024](https://www.bls.gov/news.release/cfoi.nr0.htm) |
| [03](cases/03-social-media-scams.md) | Federal Trade Commission | [Reported losses to scams on social media eight times higher than in 2020](https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2026/04/reported-losses-scams-social-media-eight-times-higher-2020) |
| [04](cases/04-electricity-capacity.md) | U.S. Energy Information Administration | [Electricity generation, capacity, and sales in the United States](https://www.eia.gov/energyexplained/electricity/electricity-in-the-us-generation-capacity-and-sales.php) |
| [05](cases/05-emergency-savings.md) | Board of Governors of the Federal Reserve System | [Report on the Economic Well-Being of U.S. Households in 2024: Savings and Investments](https://www.federalreserve.gov/publications/2025-economic-well-being-of-us-households-in-2024-savings-and-investments.htm) |
| [06](cases/06-critical-materials.md) | U.S. Government Accountability Office | [Critical Materials: Action Needed to Implement Requirements That Reduce Supply Chain Risks](https://www.gao.gov/products/gao-24-107176) |
| [07](cases/07-global-climate-year.md) | NOAA National Centers for Environmental Information | [Assessing the Global Climate in 2024](https://www.ncei.noaa.gov/news/global-climate-202413) |
| [08](cases/08-smackover-assessment.md) | U.S. Geological Survey | [Assessment of Undiscovered, Technically Recoverable Conventional Oil and Gas Resources in the Upper Jurassic Smackover Formation, U.S. Gulf Coast, 2022](https://pubs.usgs.gov/publication/fs20233046/full) |
| [09](cases/09-greenhouse-gas-sources.md) | U.S. Environmental Protection Agency | [Sources of Greenhouse Gas Emissions](https://www.epa.gov/ghgemissions/sources-greenhouse-gas-emissions) |
| [10](cases/10-kidney-disease.md) | National Institutes of Health, National Institute of Diabetes and Digestive and Kidney Diseases | [Kidney Disease Statistics for the United States](https://www.niddk.nih.gov/health-information/health-statistics/kidney-disease) |

`python3 benchmarks/validate.py benchmarks/public-documents` checks that every quote in the key is really in its case.

## Limits

- Both got everything, so this set cannot say which checker is better. It says a plain request is enough for slips like these.
- One run per checker, both by Claude Sonnet inside Claude Code with the author's own standing instructions loaded.
- One scorer (Claude Opus), who compared all 39 slips and 25 true sentences with the sources, and could tell whose reply was whose.
- The warning line at the top of each case was added after the run.
- The agent that planted the slips had read the first test's answer key.

Files: [`cases/`](cases/), [`answer-key.json`](answer-key.json), [`replies-plain/`](replies-plain/), [`replies-skill/`](replies-skill/), [`scores.json`](scores.json).
