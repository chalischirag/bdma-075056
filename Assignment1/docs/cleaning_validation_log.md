# Cleaning and validation log

The raw fixture deliberately contains four defects.

| Issue | Location | Raw value | Action |
|---|---|---|---|
| Wrong type | P003.age | "28" (string) | Convert to numeric 28 |
| Category variant | A003.status | "booked" | Standardise to "Booked" |
| Broken reference | A040.doctor_id | D099 | Remove appointment; doctor does not exist |
| Duplicate | A001 | Duplicate appointment row | Keep first copy |

## Before / after counts

| Measure | Before | After |
|---|---:|---:|
| Patients | 20 | 20 |
| Doctors | 8 | 8 |
| Appointment rows | 41 | 39 |
| Duplicate appointment extra rows | 1 | 0 |
| Wrong age types | 1 | 0 |
| Non-standard status values | 1 | 0 |
| Broken doctor references | 1 | 0 |
| Valid null city values | 1 | 1 |

## Validation rules
- Unique `_id` in each collection.
- Age is numeric and between 1 and 110 years.
- Experience is numeric and between 0 and 60 years.
- Consultation fee is positive and in INR.
- Appointment date is stored as BSON Date after import.
- Status is one of Booked, Completed, Cancelled, No-show.
- Payment status is one of Paid, Pending, Refunded.
- Every patient_id and doctor_id must reference an existing document.
- `city` may be null; other listed required fields may not be missing.

The import script applies these corrections and removes the duplicate and orphaned appointment before loading the clean `appointments` collection. The validation script then checks the loaded database.
