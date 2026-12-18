# BP01 — Credit Card Delinquency Risk
**Question:** How are the frequency and severity of recorded repayment delays associated with subsequent default, and which groups merit early supportive outreach?
**Stakeholder:** credit risk manager. **Decision:** prioritise voluntary assistance and reminders. **Population:** all 30,000 clients, Apr–Sep 2005 behaviour and subsequent-month default.

## Method
1. Project number of positive repayment codes and September status using embedded monthlyHistory.
2. Group with facets: overall, number of delayed months, September severity and monthly prevalence. Count clients and defaults before dividing.
3. Default rate = defaults / clients in the group × 100. Monthly prevalence = clients with a positive code / 30,000 × 100; not a monthly default rate.
4. Sort ordered groups and reconcile counts; smallest frequency group 298, severity group 463, so no sparse main groups. Positive codes indicate recorded delays; nonpositive is not confirmed on-time payment.

| Months with recorded delay | Clients | Defaults | Rate |
|---:|---:|---:|---:|
| 0 | 19,931 | 2,334 | 11.71% |
| 1 | 4,426 | 1,320 | 29.82% |
| 2 | 1,899 | 736 | 38.76% |
| 3 | 1,154 | 587 | 50.87% |
| 4 | 951 | 545 | 57.31% |
| 5 | 298 | 171 | 57.38% |
| 6 | 1,341 | 943 | 70.32% |

## Dashboard interpretation and recommendation
- KPI cards: 30,000 clients, 6,636 defaults, 22.12% overall default rate, 10,069 clients with any recorded delay.
- Frequency chart: rates rise from 11.71% to 70.32%. Two or more delayed months: 2,982 defaults among 5,643 clients (52.84%; 44.94% of all defaults).
- September severity: no positive code 13.83% (3,207/23,182); one month 33.95% (1,252/3,688); two months 69.14% (1,844/2,667); three or more 71.92% (333/463).
- Monthly trend Apr–Sep: 10.26%, 9.89%, 11.70%, 14.04%, 14.79%, 22.73%. April to May dips slightly; then rises. This describes recorded delays, not defaults.
- Pilot early reminders and optional repayment support after repeated delays; use current data to assess effectiveness and customer circumstances. No automated credit decisions. Association is not causal and 2005 Taiwan observations may not generalise.
