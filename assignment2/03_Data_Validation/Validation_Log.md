# Final pre-cleaning validation
Run the V01–V12 facet on credit_clients_raw and the V13 reconciliation separately. Results in outputs/ are actual Atlas responses.

| Check | Result | Action |
|---|---|---|
| Records & IDs | 30,000; IDs 1–30,000; 0 duplicate groups / mismatches | Keep all clients |
| Missing and nonnumeric required fields | 0 | No imputation |
| Age/gender/limit/default domains | 0 invalid; age 21–79; limits NT$10,000–1,000,000 | No correction |
| Education | 345 undocumented codes | Label unknown, retain code |
| Marital status | 54 undocumented codes | Label unknown, retain code |
| Negative statements | 1,930 clients | Retain signed amounts |
| Over-limit statements | 3,931 clients | Retain plausible observed values |
| Negative payments | 0 | No change |
| Repayment codes | 25,939 clients with -2 or 0; no code outside observed domain | Preserve codes; use positive codes only as delay signal |
| Incomplete history | 0 | Embed six months per client |
| Source reconciliation | All 25 column sums match CSV; 30,000 rows | Preserve original file and hash |
| Analytical coverage | 30,000 for BP01/BP02; 29,410 nonnegative September balances | Separate negative statements for mean utilisation |

Distinct from synthetic data: no errors deliberately inserted. The observed exceptions are not automatically invalid. Category ambiguities and atypical balances were documented rather than deleted.
