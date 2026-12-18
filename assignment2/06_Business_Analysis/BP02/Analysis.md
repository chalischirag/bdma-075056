# BP02 — Credit Utilisation and Portfolio Risk
**Question:** Which utilisation and credit-limit segments have higher subsequent default rates or larger billed balances among subsequent defaulters?
**Stakeholder:** credit portfolio manager. **Decision:** prioritise portfolio monitoring and supportive assistance. **Population:** all 30,000 clients, September 2005 statements with next-month default outcome.

## Method
1. Extract September statement from monthlyHistory; calculate statement utilisation proxy = bill / credit limit × 100.
2. Separate negative and zero statements; group positive ratios into mutually exclusive >0–30%, >30–60%, >60–100%, >100% categories. Group approved limits independently.
3. Calculate group counts, default rates (defaults / group clients ×100), and sum max(bill,0) among clients who subsequently defaulted. Mean utilisation uses 29,410 nonnegative balances; 590 negative excluded from mean only.
4. Reconcile all counts and monetary totals against original raw collection. All main groups have at least 590 clients; cross-tab cells below 100 are not ranked (small sample rates are unstable). Bands and floor are descriptive analyst choices, not lending rules.

| Utilisation | Clients | Defaults | Rate |
|---|---:|---:|---:|
| Negative statement | 590 | 109 | 18.47% |
| 0% | 2,008 | 534 | 26.59% |
| >0–30% | 12,195 | 2,065 | 16.93% |
| >30–60% | 4,306 | 999 | 23.20% |
| >60–100% | 8,786 | 2,293 | 26.10% |
| >100% | 2,115 | 636 | 30.07% |

| Limit (TWD) | Clients | Defaults | Rate | Positive bills of defaulters (NT$ M) |
|---|---:|---:|---:|---:|
| <50,000 | 4,311 | 1,555 | 36.07% | 23.29 |
| 50,000–99,999 | 7,139 | 1,857 | 26.01% | 70.64 |
| 100,000–199,999 | 7,400 | 1,537 | 20.77% | 89.44 |
| 200,000–499,999 | 10,222 | 1,583 | 15.49% | 123.90 |
| 500,000+ | 928 | 104 | 11.21% | 14.69 |

## Dashboard interpretation and recommendation
- KPI cards: 22.12% default rate, NT$5,024.53 million approved limits, NT$321.95 million positive September bills of subsequent defaulters, 43.24% average nonnegative utilisation proxy.
- Positive utilisation rates rise from 16.93% to 30.07%; 0% is not risk-free (26.59%). Above 60%: 10,901 clients, 2,929 defaults (26.87%); NT$259.19 million, or 80.51% of positive bills among eventual defaulters.
- <NT$50,000 limit has the highest observed rate (36.07%); NT$200,000–499,999 has the largest positive billed amount among subsequent defaulters (NT$123.90 million, 38.48% of total), despite a lower 15.49% default rate.
- Track both default rates and billed amounts; pilot supportive outreach and monitoring for high-use and large-balance groups. Evaluate with recent representative data. Statement/limit is only a utilisation proxy; positive September bills are neither actual exposure at default nor realised credit losses. No blanket changes to credit limits or eligibility.
