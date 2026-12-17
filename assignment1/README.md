# Assignment 1 — MongoDB Basics & Data Preparation

## Clinic Appointment Management

**Student:** Chirag Chalisgaonkar (075056)  
**Section:** BDA07 Section K  
**Course:** Big Data Management & Analytics (BDMA)

This assignment creates a single synthetic clinic appointment dataset, explains its embedded document design, validates and cleans the raw data, and demonstrates basic MongoDB queries. The work follows the [course assignment requirements](https://adityadua.com/BDMA/assignments.html#assignment1) and [dataset quality checklist](https://adityadua.com/BDMA/assignments.html#data-quality).

### 1. Dataset and model

| Item | Description |
|---|---|
| Source | Self-generated fictional records; no real patients or doctors |
| Period | 1–30 November 2026 |
| Simulated reporting date | 24 November 2026 |
| Raw records | 200 |
| Clean appointments | 197 |
| Patients / doctors | 40 / 5 |
| Record meaning | One scheduled clinic appointment, including completed, cancelled, no-show and scheduled outcomes |
| MongoDB model | One appointment document with embedded patient and doctor objects |
| Fee | Quoted consultation fee in INR, not a revenue measure |
| Payment channels | cash, UPI, card; null only when unpaid |

The raw file deliberately contains controlled data quality issues for the exercise. Both synthetic versions are shareable for this assignment.

- [Business requirements document](BRD.md)
- [Generation notes](01_Data/Dataset_Description.md)
- [Data dictionary](01_Data/Data_Dictionary.md)
- [Model explanation and example document](02_Data_Model/Relationships.md)

![Clinic relationships](02_Data_Model/ER_Diagram.png)

A patient and a doctor each have a logical one-to-many relationship to appointments. Both are embedded in the appointment document, not stored in independent entity collections. Repeated IDs are used to check consistency. The raw and cleaned collections are two versions of the same dataset.

### 2. Reproduce using MongoDB Compass

The original work was executed directly against MongoDB Atlas using its connector. These instructions reproduce the same operations in Compass. Use an Atlas or local MongoDB deployment where you have permission to create collections; do not enter any credentials into this repository.

#### Step A — Import the raw dataset
1. Open MongoDB Compass and connect.
2. Create database `ClinicDB` and collection `appointments_raw`; use a fresh empty collection. Do not import a second time into the populated collection.
3. Open the collection; choose **Add Data → Import JSON or CSV file**.
4. Select [raw JSON](01_Data/Raw_Data.json) and JSON format, then import.
5. The initial validation pipeline in Step B verifies insertion: expect 200 documents, 197 unique appointment IDs, 40 patient IDs and 5 doctor IDs; 196 appointment dates are BSON dates and four are intentionally strings. The actual validation outputs serve as import verification.

The optional [import command script](07_Scripts/Import_Data.js) provides an equivalent creation/insertion procedure for an authenticated mongosh session (not required for Compass, and not separately executed in the original work). It refuses an existing raw collection.

#### Step B — Pre-cleaning validation
1. Open `appointments_raw` → Aggregations → text/pipeline editor.
2. Open [validation queries](03_Data_Validation/Validation_Queries.json). Paste the **pipeline array** for V01–V12 into the editor and run. Then paste and run the V13–V14 array separately. Do not paste the enclosing documentation JSON.
3. Compare with [actual pre-cleaning output](03_Data_Validation/Validation_Outputs.json) and [validation log](03_Data_Validation/Validation_Log.md).

#### Step C — Clean the data
1. Keep `appointments_raw` intact.
2. Confirm `appointments_cleaned` does not exist or is empty.
3. Run the **pipeline array** from [cleaning commands](04_Data_Cleaning/Cleaning_Queries.json) in the raw collection's Aggregations text editor, including the final `$merge` stage. The aggregation may return no rows because it writes the results to the target collection.
4. Refresh collections. The clean collection should contain 197 appointments. The raw collection should still contain 200. Do not rerun the write pipeline into a populated target.
5. A portable [cleaned JSON export](01_Data/Cleaned_Data.json) is also provided; if importing that instead, use a new empty target and do not execute the cleaning write pipeline afterward.

#### Step D — Post-cleaning validation
Open `appointments_cleaned`. Run the same V01–V14 validation pipelines from Step B. Compare against [actual post-cleaning output](05_Post_Cleaning_Validation/Validation_Outputs.json) and [executed cleaning log](04_Data_Cleaning/Cleaning_Log.md). Confirm the issue counts are zero and reconcile all key totals.

#### Step E — Basic queries
Open the cleaned collection. Use [basic query definitions](06_MongoDB_Basic_Queries/Queries.json).

- For each find query, paste its `filter`, `projection` (Project), `sort`, and `limit` into the corresponding Compass Documents options.
- For each aggregation query, paste only its pipeline array into the Aggregations editor.
- Check [actual outputs](06_MongoDB_Basic_Queries/Outputs.json) and [query explanations](06_MongoDB_Basic_Queries/Query_Explanation.md). Limits display a sample; counts are reported separately.

### 3. Cleaning summary

| Issue | Before | After |
|---|---:|---:|
| Duplicate copies | 3 | 0 |
| Missing ages | 4 | 0 |
| Fee strings | 5 | 0 |
| Status case variants | 6 | 0 |
| Negative fees | 3 | 0 |
| Date strings | 4 | 0 |
| Inconsistent doctor names | 2 | 0 |
| Unpaid appointments with payment mode | 3 | 0 |
| White space in names | 4 | 0 |

197 unique appointments retained, three exact copies removed, and 31 distinct retained records corrected. The patient and doctor populations and all 30 days were preserved. The validation logs include checks that found no issues. The cleaned export omits MongoDB-generated _id values for portability.

### 4. Basic query results

| Query | Demonstrates | Result |
|---|---|---|
| Q01 | Filter completed appointments | 111 matches |
| Q02 | Projection | 5 sample documents, 197 eligible |
| Q03 | Sort scheduled appointments | 43 matches |
| Q04 | Count | 111 completed |
| Q05 | Embedded patient history | 4 appointments for P006 |
| Q06 | Compound embedded filter | 9 scheduled appointments for D003 |
| Q07 | Group/count by doctor | 40 + 40 + 39 + 39 + 39 = 197 |
| Q08 | Filter fee and payment channel | 28 paid UPI appointments with quoted fee ≥ INR 700 |

Final status totals: 111 completed, 43 scheduled, 23 cancelled and 20 no-show (197). Payment modes: cash 26, UPI 40, card 34, null 97 (197). The 100 non-null modes correspond to the 100 paid appointments.

**Reading the queries:** A filter selects matching documents; projection selects fields (1 includes, 0 excludes _id); sorting uses 1 for ascending and -1 for descending; limit restricts displayed records, not total matches. Dot notation accesses embedded fields without joins. Grouping counts records belonging to the same doctor, and the count aggregation counts all matching documents.

### 5. Repository organisation

| Folder | Contents |
|---|---|
| [01_Data](01_Data) | Raw and cleaned dataset, dataset description and dictionary |
| [02_Data_Model](02_Data_Model) | Relationship diagram and model explanation |
| [03_Data_Validation](03_Data_Validation) | Pre-cleaning validation queries, results and log |
| [04_Data_Cleaning](04_Data_Cleaning) | Cleaning pipeline and executed cleaning log |
| [05_Post_Cleaning_Validation](05_Post_Cleaning_Validation) | Actual repeated validation output; reuses the initial validation queries |
| [06_MongoDB_Basic_Queries](06_MongoDB_Basic_Queries) | Eight basic queries, outputs and explanation |
| [07_Scripts](07_Scripts) | Optional generation and import scripts |

To regenerate the raw dataset, run `python3 07_Scripts/Generate_Data.py` from this folder. It writes Raw_Data.json beside the script with deterministic seed 75056; its content matches the provided 01_Data/Raw_Data.json.

### 6. Limitations and AI-use disclosure

Synthetic data describes a fictional clinic only. Results cannot be generalised to real clinics. Follow-up visit classification considers the available November history, not all prior patient visits. Consultation fees are quoted rather than actual receipts. The embedded model repeats entity attributes, which can become inconsistent and require cross-document checks.

AI assistance (ChatGPT) was used for synthetic dataset generation, MongoDB query development and execution, validation and cleaning documentation, and preparation of this repository. The included outputs are actual MongoDB results. The student is responsible for understanding and explaining the work.

No dashboard is required for Assignment 1. No credentials or connection strings are included.
