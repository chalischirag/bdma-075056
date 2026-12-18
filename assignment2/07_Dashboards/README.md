# MongoDB Atlas dashboards
Two dashboards created manually by the student, using aggregate-only verified collections. The student supplied both public links; link-to-title order has not been independently verified:
- [Dashboard link 1](https://charts.mongodb.com/charts-project-0-jggikoa/public/dashboards/6800dc1f-54b0-43f0-9d3d-85c707a13b16)
- [Dashboard link 2](https://charts.mongodb.com/charts-project-0-jggikoa/public/dashboards/a0f3ad2d-5428-4781-81b9-1f1c9b40c3cc)

![BP01 dashboard](BP01/Dashboard.webp)
![BP02 dashboard](BP02/Dashboard.webp)

The supplied BP01 screenshot is a fallback captured before the student confirmed chronological sort correction; read Apr–Sep in calendar order from verified outputs. The live dashboard correction is student-confirmed, not independently rechecked. Chart titles/axis labels in the screenshots may show raw aggregation names; percentages are already scaled, amounts in NT$ millions use pre-scaled fields.

## Reproduce charts
Build each collection by running its build pipeline on credit_clients_cleaned; verify using the corresponding verification pipeline on the chart-ready collection. BP01 has 18 records; BP02 has 12. Each label is unique within each chart; Max displays the precomputed aggregate without altering it.

| Dashboard | Filter chart | Visual | X | Y / KPI |
|---|---|---|---|---|
| BP01 | overall | Four number cards | — | clients, defaults, rate, delayedClients |
| BP01 | default_by_delay_frequency | Column | label | rate |
| BP01 | default_by_september_severity | Column | label | rate |
| BP01 | monthly_positive_delay_rate | Line | label (ascending calendar order) | rate |
| BP02 | overall | Four number cards | — | rate, totalCreditLimitMillions, positiveBilledAmountOfDefaultersMillions, meanUtilisation |
| BP02 | default_by_utilisation | Column | label | rate |
| BP02 | risk_by_credit_limit | Column | label | rate |
| BP02 | risk_by_credit_limit | Column | label | positiveBilledAmountOfDefaultersMillions |

Use Max for all values; rates already percentages, monetary fields already millions. Avoid a second percent or million conversion. Underlying client-level data is not published through these aggregate chart collections.
