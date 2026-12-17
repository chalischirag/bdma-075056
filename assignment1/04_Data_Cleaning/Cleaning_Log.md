# Executed cleaning and post-cleaning validation
Chirag Chalisgaonkar | 075056 | BDA07 Section K | BDMA Assignment 1

## MongoDB execution
Source: ClinicDB.appointments_raw (200). Destination: ClinicDB.appointments_cleaned (197).
The user approved creation of the cleaned collection, preservation of the raw source, the specified corrections and repeated validation. Previewed the transformations with the same read-only checks, then ran the provided aggregation ending in $merge into the new collection. The destination did not exist before execution; the pipeline uses whenMatched: fail to avoid overwriting a matching document. The raw collection was counted again afterward (200).

## Cleaning actions and affected counts
| Problem | Before | Action executed | After |
|---|---:|---|---:|
| Duplicate appointment copies | 3 | Sort by _id, group by appointmentId, keep first exact copy | 0 |
| Missing age | 4 | Fill from the one consistent age observed for the same patient ID (V13) | 0 |
| Fee strings | 5 | Convert to BSON int | 0 |
| Status spelling/case variants | 6 | Map completed/scheduled lower-case variants to intended category | 0 |
| Negative fee | 3 | Restore fixed positive fee according to doctor ID and generator rules | 0 |
| Dates stored as strings | 4 | Parse DD/MM/YYYY or YYYY-MM-DD into BSON date (UTC date-only) | 0 |
| Doctor name variants | 2 | Correct documented D003 and D004 spelling errors using same-ID frequency and roster | 0 |
| Unpaid payment with recorded mode | 3 | Set paymentMode to null for unpaid documents | 0 |
| Whitespace in patient names | 4 | Trim the leading/trailing spaces | 0 |

Three exact copies removed; 31 distinct retained documents corrected. Independent cross-check of raw file versus MongoDB-exported clean documents confirms all 197 business rows matched these transformations, excluding the automatically generated _id.

## Reconciliation
| Metric | Raw | Clean |
|---|---:|---:|
| Documents | 200 | 197 |
| Unique appointment IDs | 197 | 197 |
| Unique patient IDs | 40 | 40 |
| Unique doctor IDs | 5 | 5 |
| Days covered | 30 | 30 |
| Age present | 196 | 197 |
| BSON date | 196 | 197 |
| BSON integer fee | 195 | 197 |
| Paid appointments | 102 | 100 |
| Paid appointments with permitted mode | 102 | 100 |
| Completed (normalised) | 113 | 111 |
| Cancelled | 23 | 23 |
| No-show | 21 | 20 |
| Scheduled (normalised) | 43 | 43 |

Clean payment modes: cash 26, UPI 40, card 34, null 97. The 100 non-null modes match the 100 paid appointments. Status counts sum to 197.
All repeated V01–V14 checks completed successfully. V05 validity counts are all zero; no missing required scalar fields, doctor/patient attribute conflicts, or scheduling conflicts remain; no broken external references apply because entities are embedded. These results establish conformity to the defined synthetic model, not real-world clinic accuracy.

## Artefacts
- Cleaning pipeline: Cleaning_Queries.json (run once into empty/nonexistent target).
- Actual repeated validation outputs: [post-cleaning output](../05_Post_Cleaning_Validation/Validation_Outputs.json) (reuse [initial validation queries](../03_Data_Validation/Validation_Queries.json) on the clean collection).
- MongoDB-exported cleaned records: Cleaned_Data.json (omits system-generated _id for portability).
- The original raw file and before-cleaning outputs are retained unchanged.


## Final status
All generation, import, validation, cleaning, relationship documentation and basic MongoDB queries have been completed. Results are retained with their corresponding numbered workflow stages; GitHub publication remains pending.
