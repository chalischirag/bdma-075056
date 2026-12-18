# Business Requirements Document — Credit Card Risk Analysis
**Chirag Chalisgaonkar | 075056 | BDA07 Section K | BDMA Assignment 2**

## Objective and scope
A credit-card portfolio team needs to understand how historical repayment behaviour and statement utilisation relate to next-month default, and how to prioritise monitoring and supportive customer outreach. Use all 30,000 historical clients from the UCI Default of Credit Card Clients dataset, Taiwan, April–September 2005, with the subsequent-month default flag. All monetary amounts are New Taiwan dollars (TWD).

| Business problem | Stakeholder | Decision | Measurement |
|---|---|---|---|
| BP01 — Credit Card Delinquency Risk | Credit risk manager | Prioritise early, supportive interventions based on recorded payment delays | Default rate by delay frequency and September delay severity; monthly positive-delay prevalence |
| BP02 — Credit Utilisation and Portfolio Risk | Portfolio manager | Monitor groups with higher observed default rates or concentrated billed balances | Default rate by statement utilisation and limit band; positive September bills of subsequent defaulters |

## Requirements
- Preserve a single source dataset and an embedded client document model with six monthly history entries.
- Validate meaning, types, completeness, uniqueness, domain rules, and analytical coverage; retain original values when ambiguous.
- Use MongoDB aggregation with reproducible queries and actual saved outputs.
- Reconcile group totals to source totals; show explicit denominators, units, time period and group sizes.
- Provide two Atlas dashboards, actionable findings and limitations. Use descriptive, not causal, interpretations.

## Acceptance criteria
30,000 unique clients before and after; 180,000 monthly records; 6,636 subsequent defaults; no unexplained loss of data; all 25 source sums agree with Atlas; every cleaned document matches the expected transformation. Both business analyses reconcile their counts; BP02 reconciles monetary totals too. Groups used for main comparisons have adequate support; cross-tab cells with fewer than 100 clients are not ranked.

## Out of scope
Real-time decision-making, automated lending or credit-limit changes, customer-level recommendations, prediction models, realised credit losses and recovery analysis. The data is historical and geographically limited. Recommendations are proposals for evaluation on recent representative data, not actions for identified people.
