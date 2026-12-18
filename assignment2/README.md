# Assignment 2 — MongoDB Aggregation and Business Analysis
## Credit Card Delinquency & Portfolio Risk
**Chirag Chalisgaonkar (075056) | BDA07 Section K | FORE School of Management**

Analysis of 30,000 real historical credit-card clients from Taiwan, April–September 2005, using MongoDB Atlas and Compass. Both business problems use the same source dataset and embedded client document model.

| Metric | Result |
|---|---:|
| Raw / cleaned records | 30,000 / 30,000 |
| Embedded monthly records | 180,000 |
| Subsequent defaults | 6,636 (22.12%) |
| Clients with any positive delay code | 10,069 |
| Average nonnegative statement utilisation proxy | 43.24% (29,410 clients) |

## 1. Folder guide
| Folder | Contents |
|---|---|
| [BRD](BRD.md) | Business objectives, stakeholders, decisions and acceptance criteria |
| [01_Data](01_Data/) | Source CSV, raw JSON, cleaned JSON (ZIP), licence and dictionary |
| [02_Data_Model](02_Data_Model/) | ER-style embedded diagram and relationships |
| [03_Data_Validation](03_Data_Validation/) | Pre-cleaning pipeline, actual outputs, validation log |
| [04_Data_Cleaning](04_Data_Cleaning/) | Transformation pipeline, preview, actual write response and cleaning log |
| [05_Post_Cleaning_Validation](05_Post_Cleaning_Validation/) | Repeated checks, exact document reconciliation and outputs |
| [06_Business_Analysis](06_Business_Analysis/) | Two distinct problems, analysis pipelines, actual outputs, findings and recommendations |
| [07_Dashboards](07_Dashboards/) | Atlas links, screenshot fallbacks, build/verify pipelines, chart-ready outputs |
| [08_Scripts](08_Scripts/) | Optional offline regeneration from source CSV and verification |
| [09_Report](09_Report/) | One-page assignment report |

## 2. Dataset and design
Source: [UCI Default of Credit Card Clients](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients), I-Cheng Yeh (2009), CC BY 4.0; [Kaggle CSV mirror](https://www.kaggle.com/datasets/uciml/default-of-credit-card-clients-dataset). One client per document; six monthly history entries embedded in one array. Read [dataset description](01_Data/Dataset_Description.md), [dictionary](01_Data/Data_Dictionary.md) and [model](02_Data_Model/Relationships.md). No synthetic records. Source data preserved; two portable JSON versions reconstructed from source, with local reconciliation checks. Actual Atlas database execution is documented separately.

![Embedded model](02_Data_Model/ER_Diagram.png)

## 3. Reproduce in MongoDB Compass
Use a fresh database named credit_card_risk and authorized connection (no credentials in repo).
1. Create empty credit_clients_raw and import 01_Data/Raw_Data.json as JSON (not CSV; the raw target has a literal dotted field name). Use a MongoDB deployment supporting $getField. Verify import via query counts before continuing. If a Compass version rejects literal dotted names, import with compatible MongoDB tooling instead; don't silently rename the field.
2. On raw collection → Aggregations → text mode, run each JSON pipeline array in 03_Data_Validation/queries separately; match actual outputs. If a file wraps named pipelines, paste only the pipeline array.
3. Run 04_Data_Cleaning/queries/C01_cleaning.json on raw, with an empty/nonexistent clean target. Its $merge writes to credit_clients_cleaned; zero output documents is normal. Do not overwrite unrelated data. Alternatively download and extract [Cleaned_Data.zip](01_Data/Cleaned_Data.zip) to obtain the complete Cleaned_Data.json, then import it into an empty clean collection and skip C01. The archive is lossless; it contains all 30,000 cleaned records.
4. On clean run P01–P12 in 05_Post_Cleaning_Validation/queries. Run P13 on raw. Verify 30,000 exact matches and 180,000 month entries.
5. On clean run BP01_analysis.json and BP02_analysis.json in their respective query folders. Run BP02_raw_reconciliation.json on raw. Compare actual outputs and reconciliation files. Read Analysis.md for denominators and interpretations.
6. Build and verify the dashboard collections from 07_Dashboards as instructed in its README; use the supplied public dashboard links and screenshot fallback. Only the designated targets are written by build pipelines.

## 4. Main findings
- [BP01 — Delinquency](06_Business_Analysis/BP01/Analysis.md): observed default rate rises from 11.71% (0 delayed months) to 70.32% (6); September 3+ month delay group 71.92%. Consider supportive early intervention and validate its effectiveness.
- [BP02 — Utilisation and portfolio risk](06_Business_Analysis/BP02/Analysis.md): positive utilisation >100% has 30.07% rate. <NT$50k limit group has 36.07% rate; NT$200k–499,999 group accounts for NT$123.90M positive September bills among subsequent defaulters. Monitor both rates and billed amounts, not one alone.

Historical associations do not establish causality or current risk. Billed amounts are not realised losses. No automatic lending decisions; validate with recent representative data.

## 5. Evidence and academic integrity
All original query arrays and actual saved Atlas responses are included; reconciliation files distinguish actual database output from locally calculated comparisons. Missing values or duplicates were not invented. A portable JSON preparation script is optional; no separate data import script is needed. ChatGPT assisted with schema design, queries, data preparation, verification and documentation; student approved the scope and created Atlas dashboards. Refer to [assignment brief](https://adityadua.com/BDMA/assignments.html#assignment2).
