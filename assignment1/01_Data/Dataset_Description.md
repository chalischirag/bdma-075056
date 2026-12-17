# BDMA Assignment 1 — Clinic appointment dataset (generation notes)

**Chirag Chalisgaonkar | 075056 | BDA07 Section K**

- Source: original, synthetic dataset generated for coursework with AI assistance. All names and records are fictional; no real patient data is used. The dataset can be shared for this assignment.
- Unit of observation: one scheduled clinic appointment, including completed, cancelled, no-show and scheduled appointments.
- Scope: one hypothetical clinic, November 2026, 40 unique patient IDs, five doctor IDs, 197 unique appointments plus three duplicate copies (200 raw documents).
- Reproduce: run `python3 Generate_Data.py` using Python 3; the deterministic seed is 75056. No third-party dependencies. The resulting JSON can be imported directly into MongoDB Compass.
- Snapshot assumption: end of 24 November 2026. Appointments after that day are scheduled; earlier ones have a recorded outcome. Appointment times use local clinic time (IST); date-only values are encoded at midnight UTC to preserve the calendar date.
- Each appointment embeds a patient object and a doctor object. Patient and doctor IDs repeat for repeat appointments. No separate source collections or foreign keys are required. Cross-document ID consistency must be checked.
- Patients are simulated adults aged 18–75. The fictional doctors have fixed quoted consultation fees (INR) of 500, 700, 800, 650 and 750 by doctor ID D001–D005 respectively. A consultation fee is the quoted fee, not necessarily revenue collected.
- Only completed appointments may be marked paid in this simulation. Unpaid appointments should have null payment mode; valid non-null modes are exactly cash, UPI and card. No-shows, cancellations and future appointments remain unpaid.
- New/follow-up visit type reflects prior completed appointments with the same doctor within the simulated period; history outside the period is unavailable.
- Duplicate copies and deliberately introduced anomalies simulate data entry errors. Generator assertions check planned counts, but they are **not MongoDB validation or cleaning evidence**. Those checks were executed separately in MongoDB Atlas and can be reproduced in Compass using the supplied queries.

## Planned data quality issues

| Issue | Injected count |
|---|---:|
| Exact duplicate copies (duplicate appointment IDs) | 3 |
| Missing/null patient age | 4 |
| Fee stored as a string | 5 |
| Lowercase appointment status variants | 6 |
| Negative consultation fee | 3 |
| Dates stored as strings (two formats) | 4 |
| Inconsistent doctor name for an existing ID | 2 |
| Unpaid appointment with non-null payment mode | 3 |
| Patient name with extra whitespace | 4 |

These anomalies are inserted in distinct original appointment documents. Duplicates are copies of otherwise unmodified records. No non-null invalid payment mode categories are introduced. There are no separate entity collections; report broken-reference checks as not applicable, explain the model and check consistency of embedded entities instead. Preserve the raw file before cleaning.
