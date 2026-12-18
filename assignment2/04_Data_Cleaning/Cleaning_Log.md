# Final cleaning trail
C01 on credit_clients_raw projects the approved embedded document, then merges into credit_clients_cleaned by _id. Raw remains untouched. The write stage returns no result rows; actual execution response, preview and post-cleaning checks establish the results.

| Transformation / decision | Affected clients | Final result |
|---|---:|---|
| Raw and cleaned counts | 30,000 | 30,000 each, 0 removed |
| Education 0/5/6 | 345 | unknown label; original code preserved |
| Marital 0 | 54 | unknown label; original code preserved |
| Six monthly groups reorganised | 30,000 | 180,000 ordered embedded entries |
| Default flag 0/1 converted | 30,000 | Boolean: 6,636 true, 23,364 false |
| Signed negative bills retained | 1,930 | Unchanged |
| Over-limit statements retained | 3,931 | Unchanged |
| Ambiguous repayment codes retained | 25,939 | Unchanged |
| Nulls / duplicates / invalid domains | 0 | No invented corrections |

P01–P12 repeat the relevant checks and validate model fields; P13 checks exact expected transformed documents. No imputation or statistical outlier deletion was performed. Portable JSON files were regenerated from the same CSV using the script; the saved Atlas outputs are the evidence of actual execution.
