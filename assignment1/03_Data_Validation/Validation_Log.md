# Clinic appointment dataset — validation and cleaning log
BDMA Assignment 1 | Chirag Chalisgaonkar | 075056 | BDA07 Section K

## Work completed so far
1. Reviewed the course assessment requirements: https://adityadua.com/BDMA/assignments.html
2. Approved domain, single embedded dataset design, 200 raw documents, 40 patients, 5 doctors, November 2026 and exact payment categories.
3. Generated synthetic source deterministically (seed 75056). All names and observations are fictional; raw errors are deliberately injected and documented.
4. Created ClinicDB.appointments_raw on MongoDB Atlas and imported 200 documents in four batches. Verified 197 distinct appointment IDs, 40 patient IDs and 5 doctor IDs. Existing databases were preserved.
5. Defined the intended data dictionary and executed two read-only MongoDB aggregation pipelines on the raw collection. Results are captured in the accompanying output JSON. Reproduce in Compass using the pipeline arrays in the query JSON.

## Actual before-cleaning evidence
| Check | MongoDB result | Intended next action (not executed) |
|---|---|---|
| V01 scope | 200 raw rows, 197 unique appointments, 40 patients, 5 doctors, 30 days covered; dates 1–30 Nov | Reconcile 197 after deduplication |
| V02 duplicates | 3 duplicate ID groups (A0002, A0016, A0035); 2 records per group with one distinct version each | Keep one copy of each appointment |
| V03 required values | 4 missing ages (2 absent, 2 explicit null); 0 missing values in other required scalar fields | Restore ages using same patient ID (V13) |
| V04 BSON types | 196 dates / 4 string dates; 195 int fees / 5 strings; 196 int ages / 2 null / 2 absent; all IDs and category fields strings; both embedded objects valid type | Convert string dates and fees; restore age |
| V05 validity: categories | 6 appointment status case variants; all other category values valid; no blank names | Map completed → Completed and scheduled → Scheduled |
| V05 validity: fee | 3 non-positive fees, all parseable; the same 3 violate doctor fee rule | Restore fixed positive fee from generation rules |
| V05 validity: dates and times | 4 date strings; all dates parseable, none outside November, zero time or date/status rule violations | Convert supported date formats to BSON date |
| V05 validity: payment | 3 unpaid records have non-null mode; no invalid mode categories, paid-without-mode or paid-non-completed records | Null payment mode on unpaid documents |
| V05 validity: IDs/age | No invalid IDs or observed age range/type violations among present ages | Retain valid values |
| V05/V06 patient consistency | 4 patient IDs each have whitespace name variants; 4 affected records; no conflicting known ages/genders | Trim names |
| V07/V14 doctor consistency | D003 and D004 each have one misspelt name on one unique appointment, versus 38 appointments with consistent spelling each | Standardise by ID using documented doctor roster |
| V08–V09 scheduling | No clashes between distinct appointment IDs for doctor or patient | No change |
| V10 payment modes | null 95, UPI 43, card 34, cash 28; total 200 | Repeat and reconcile after cleaning |
| V11 appointment status | Cancelled 23, Completed 109, No-show 21, Scheduled 41, completed 4, scheduled 2; total 200 | Recheck after case normalisation and deduplication |
| V12 analytical coverage | 196/200 ages present (98%); 102/102 paid records have a valid channel; 200/200 dates and fees parseable | Recheck complete coverage after cleaning |
| V13 age recovery | P006: 40 (A0193); P011: 54 (A0179); P025: 27 (A0168); P036: 39 (A0164); each has one known age among matching appointments | Restore only from consistent same-ID values |
| Broken foreign references | Not applicable: no separate entity collections; valid embedded patient and doctor identifiers, checked consistency | Retain embedded structure |

## Quality checklist
- Source/scope: synthetic and reproducible, documented period and record unit.
- Meaning/types: intended BSON types, domain values, missing-value rules and INR unit specified.
- Uniqueness/relationships: duplicate appointment business keys, embedded entity identity and same-ID details checked.
- Validity/plausibility: category, fee, age, date, payment and scheduling rules checked; no blind outlier deletion.
- Cleaning trail: raw data preserved; proposed corrections listed above, actual transformations and post-cleaning counts are recorded in the separate Cleaning_Log.md.
- Fitness: source covers all 30 days; basic queries on unpaid/paid records, specialty, status and repeat visits are supported after cleaning. Artificial data and lack of pre-November history limit generalisation; quoted fees are not revenue.


The approved cleaning was subsequently performed in MongoDB. See [Cleaning log](../04_Data_Cleaning/Cleaning_Log.md) and [post-cleaning output](../05_Post_Cleaning_Validation/Validation_Outputs.json).
