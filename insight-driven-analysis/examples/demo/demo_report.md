# Period review: Central leads on volume, Coast on rate, and 7 units need action

Synthetic demo for the insight-driven analysis guide. 48 units in 6 regions, one period compared with the period before. All data is randomly generated.

## Headline

| Units | Outcomes | Rate per 1,000 | Units needing action | Top 10 units hold |
|---|---|---|---|---|
| **48** | **3,169** | **35** | **7 of 48** | **44%** |
| 6 regions | +261 vs previous period | +2.9 vs previous period | score below 3.6; West has 2 | of all outcomes |

Central has the most outcomes because it has the most heads; per 1,000 heads it is below the all-region rate. Coast has the best rate at 55 per 1,000, 1.8× West. Outcomes are concentrated: ten units hold 44%. 18 of 48 units have a lower rate than last period, and 7 score below the acceptable band.

## Key findings

### 1. Central leads on volume, but Coast produces 1.8× as many outcomes per head

Central has 1,221 outcomes from 39,989 heads, a rate of 31 per 1,000. Coast has 249 from 4,518, a rate of 55. The all-region rate is 35; regions above it are coloured, regions below are grey. Read the left panel for volume and the right for rate.

![Outcomes by region: count and rate per 1,000 heads with the all-region benchmark](demo_report/region.png)

> Heads are the period-end head count; units that opened during the period are counted in full.

### 2. Ten of 48 units hold 44% of all outcomes

The largest unit, Central-06, has 281 outcomes; the median unit has 52. The bottom half of units together hold 23%. Regional totals therefore move with a few units.

![Outcomes per unit, ranked, with cumulative share](demo_report/concentration.png)

### 3. 18 units have a lower rate than last period; the three largest falls are in South, Coast, Central

South-05 fell 20.2 per 1,000 on a base of 593 heads; Coast-06 fell 13.9. Falls larger than 5 per 1,000 are coloured red. The label on each bar gives the base, because a small base moves the rate easily.

![Twelve units with the largest fall in rate per 1,000 versus the previous period](demo_report/change.png)

### 4. 7 units score below the acceptable band, 2 of them in West

The all-unit average score is 4.06, which looks healthy. Split into bands, 7 units are below 3.6 (act), 15 are between 3.6 and 4.0 (watch), and 26 are above 4.0. The left panel is what an average shows; the right panel is what it hides.

![Average score by region versus the distribution of units by band](demo_report/distribution.png)

## Watchlist

- **South-05.** Rate fell 20.2 per 1,000 on 593 heads.
- **Coast-06.** Rate fell 13.9 per 1,000 on 359 heads.
- **Central-03.** Rate fell 13.1 per 1,000 on 3,580 heads.
- **West.** 2 of its 8 units score below 3.6.
- **West.** Lowest rate, 30 per 1,000, and 4 of its units fell.

## Method and data

- **Source.** Randomly generated with `numpy.random.default_rng(7)` in `demo_build.py`.
- **Rate.** Outcomes ÷ heads × 1,000. Regional rates use regional totals, not the mean of unit rates.
- **Bands.** Score < 3.6 act, 3.6–4.0 watch, > 4.0 good. Thresholds are illustrative.
- **Change.** Rate this period minus rate in the previous period, same heads.
- **Reproduce.** `python demo_build.py`.

---

## Appendix A. Regions

| Region | Units | Heads | Outcomes | Outcomes (prev) | Rate / 1,000 | Rate (prev) |
|---|---|---|---|---|---|---|
| Central | 10 | 39,989 | 1,221 | 1,104 | 30.5 | 27.6 |
| Coast | 6 | 4,518 | 249 | 218 | 55.1 | 48.3 |
| East | 7 | 10,694 | 496 | 444 | 46.4 | 41.5 |
| North | 8 | 12,478 | 475 | 447 | 38.1 | 35.8 |
| South | 9 | 11,639 | 386 | 388 | 33.2 | 33.3 |
| West | 8 | 11,474 | 342 | 307 | 29.8 | 26.8 |

## Appendix B. Units

| Region | Unit | Heads | Outcomes | Rate / 1,000 | Change | Score |
|---|---|---|---|---|---|---|
| Coast | Coast-06 | 359 | 30 | 83.6 | -13.9 | 4.0 |
| Coast | Coast-03 | 934 | 63 | 67.5 | 13.9 | 3.2 |
| East | East-02 | 2,135 | 141 | 66.0 | 10.3 | 4.5 |
| Coast | Coast-02 | 412 | 27 | 65.5 | 9.7 | 4.0 |
| Coast | Coast-01 | 763 | 42 | 55.0 | 17.0 | 3.9 |
| South | South-04 | 2,077 | 113 | 54.4 | -3.4 | 4.1 |
| Central | Central-06 | 5,298 | 281 | 53.0 | 1.5 | 4.3 |
| North | North-07 | 1,854 | 97 | 52.3 | -2.7 | 3.8 |
| West | West-02 | 2,282 | 114 | 50.0 | 14.0 | 4.5 |
| Central | Central-03 | 3,580 | 178 | 49.7 | -13.1 | 4.1 |
| East | East-03 | 2,085 | 98 | 47 | 5.3 | 4.8 |
| Coast | Coast-04 | 865 | 39 | 45.1 | -3.5 | 5 |
| North | North-01 | 2,395 | 106 | 44.3 | -3.8 | 4.7 |
| East | East-05 | 2,430 | 106 | 43.6 | 3.3 | 3.9 |
| East | East-06 | 1,194 | 52 | 43.5 | 5.0 | 3.9 |
| South | South-08 | 1,662 | 70 | 42.1 | 11.4 | 3.1 |
| North | North-08 | 1,336 | 55 | 41.2 | 2.2 | 4.5 |
| Coast | Coast-05 | 1,185 | 48 | 40.5 | 7.6 | 3.6 |
| West | West-01 | 1,583 | 61 | 38.5 | -1.9 | 5.0 |
| South | South-02 | 2,145 | 82 | 38.2 | 2.3 | 4.8 |
| East | East-01 | 958 | 36 | 37.6 | 4.2 | 4.0 |
| Central | Central-01 | 3,075 | 112 | 36.4 | 4.9 | 4.2 |
| North | North-02 | 1,787 | 65 | 36.4 | 6.7 | 4.1 |
| West | West-05 | 1,361 | 48 | 35.3 | 7.3 | 5 |
| North | North-06 | 965 | 34 | 35.2 | -7.2 | 3.6 |
| East | East-04 | 1,199 | 41 | 34.2 | -4.2 | 3.9 |
| South | South-07 | 975 | 32 | 32.8 | 2.0 | 3.6 |
| West | West-07 | 1,630 | 52 | 31.9 | 5.5 | 2.6 |
| East | East-07 | 693 | 22 | 31.8 | 8.7 | 4.3 |
| Central | Central-08 | 3,856 | 122 | 31.6 | 8.6 | 4.2 |
| North | North-04 | 1,651 | 52 | 31.5 | 16.4 | 4.2 |
| Central | Central-05 | 2,692 | 80 | 29.7 | 16.3 | 4.1 |
| South | South-06 | 542 | 16 | 29.5 | 9.2 | 3.8 |
| Central | Central-07 | 2,860 | 83 | 29.0 | 10.1 | 3.4 |
| North | North-05 | 784 | 22 | 28.1 | -2.5 | 3.8 |
| West | West-08 | 692 | 19 | 27.5 | -8.7 | 3.7 |
| North | North-03 | 1,706 | 44 | 25.8 | 5.3 | 4.2 |
| South | South-03 | 1,775 | 39 | 22.0 | -7.3 | 3.9 |
| Central | Central-04 | 4,988 | 109 | 21.9 | 8.4 | 4.8 |
| West | West-04 | 1,096 | 23 | 21.0 | 12.8 | 3.4 |
| Central | Central-09 | 5,743 | 118 | 20.6 | -3.7 | 4.2 |
| Central | Central-02 | 2,771 | 56 | 20.2 | -5.0 | 4.1 |
| Central | Central-10 | 5,126 | 82 | 16 | 5.5 | 3.8 |
| South | South-01 | 1,190 | 18 | 15.1 | 0.8 | 3.9 |
| South | South-09 | 680 | 9 | 13.2 | -2.9 | 4.2 |
| West | West-06 | 1,756 | 22 | 12.5 | -8.5 | 3.9 |
| South | South-05 | 593 | 7 | 11.8 | -20.2 | 4.0 |
| West | West-03 | 1,074 | 3 | 2.8 | -5.6 | 4.1 |
