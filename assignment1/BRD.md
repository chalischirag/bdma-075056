# Business Requirements Document (BRD)
## Clinic Appointment Management — BDMA Assignment 1

| Document information | Details |
|---|---|
| Prepared by | Chirag Chalisgaonkar |
| Roll number | 075056 |
| Section | BDA07 Section K |
| Domain | Healthcare clinic appointment administration |
| Scope | Synthetic data preparation and MongoDB query demonstration |
| Version | 1.0 |

## 1. Business background and problem

A fictional outpatient clinic needs a consistent way to organise its appointment records. The clinic must know which patients have booked consultations, which doctors are assigned, whether visits were completed, and whether consultation fees were paid.

If appointment records are duplicated, incomplete or entered inconsistently, staff may miscount bookings, misunderstand a patient's appointment history or produce inaccurate payment summaries. A single, validated appointment dataset would make these routine information needs easier to address.

This is a hypothetical business case for coursework, not an account of an observed clinic or a deployed appointment application.

## 2. Business objectives

- Maintain one understandable dataset covering appointment, patient, doctor and payment information.
- Improve reliability through defined field types, valid categories, duplicate checks and consistency rules.
- Allow clinic staff to retrieve patient appointment history and doctor schedules without joining separate collections.
- Support basic operational reporting, including appointment status, workload by doctor and payment modes.
- Keep a traceable record of raw data, corrections, validation and query results.

## 3. Stakeholders

| Stakeholder | Information need |
|---|---|
| Clinic administrator | Reliable counts, status summaries and workload visibility |
| Receptionist | Find appointment records and upcoming doctor appointments |
| Doctor | Review assigned appointments and associated patient details |
| Billing staff | Know payment status, quoted consultation fees and payment mode |
| Patient | Accurate booking and appointment history information (represented through fictional records) |

## 4. Scope

**In scope:** One simulated clinic, 40 patients, five doctors and appointment records for November 2026; appointment identifiers, patient/doctor details, dates, time, status, visit type, quoted fees and payment information; validation, cleaning and MongoDB retrieval/reporting queries.

**Out of scope:** Actual patient data, clinical diagnoses or treatment, live scheduling or booking forms, user accounts/access control, insurance or payment processing, notifications, medical records and production application deployment. Doctor availability outside recorded appointments cannot be established.

## 5. Business requirements

| ID | Business requirement | How addressed / evidence |
|---|---|---|
| BR01 | Retain a unique identity for each appointment. | Unique appointmentId after cleaning; duplicate validation and reconciliation. |
| BR02 | Identify the patient and assigned doctor associated with each appointment. | Embedded patient and doctor objects with stable IDs; model and consistency checks. |
| BR03 | Retrieve a patient's appointment history. | Query Q05 filters on patient.patientId. |
| BR04 | Retrieve scheduled appointments for a specified doctor in chronological order. | Query Q06 filters on doctor.doctorId and appointmentStatus, then sorts by date/time. |
| BR05 | Identify appointment outcomes and count completed visits. | Q01, Q03 and Q04; valid appointment status categories. |
| BR06 | Record quoted consultation fees, payment status and payment mode consistently. | Data dictionary, payment and fee validation, query Q08. |
| BR07 | Summarise the number of recorded appointments by doctor and specialty. | Q07 groups and counts using embedded attributes. |
| BR08 | Preserve the original data and demonstrate corrections transparently. | Separate raw/clean data and collections; validation queries, cleaning pipeline and actual outputs. |
| BR09 | Make the dataset and analytical checks reproducible. | JSON files, optional generation/import scripts, README and runnable queries. |

## 6. Business rules

- One document represents one appointment; each appointment must have one patient and one doctor.
- Appointment ID must be unique in the cleaned dataset. Patient and doctor IDs can recur, but their embedded identity details must be consistent.
- Distinct appointments cannot assign the same patient or doctor to the same date/time slot.
- Appointment dates must fall within November 2026; observed outcomes are interpreted relative to the simulated 24 November reporting date.
- Appointment status must be Completed, Cancelled, No-show or Scheduled; visit type must be New or Follow-up.
- Quoted consultation fees must be positive integers in INR, consistent with the generated doctor fee schedule.
- Payment status must be Paid or Unpaid. Only a completed appointment can be paid under this simulation's rules.
- Valid non-null payment mode values are exactly cash, UPI and card; unpaid appointments must have null payment mode.
- Required fields must be present with valid types. Patient ages must fall within the generated adult cohort (18–75 years).

## 7. Assumptions and limitations

- Records, names and fee schedules are fictional, with controlled imperfections deliberately introduced for the preparation exercise.
- Reporting snapshot is the end of 24 November 2026; scheduled appointments after that date are not predictions or actual visits.
- Patient and doctor identities are stable throughout the simulated month. Follow-up classification uses only available in-period history.
- Quoted consultation fee is not equivalent to revenue received. No payment transactions are processed.
- Business needs are plausible examples; there has been no stakeholder interview or production deployment.

## 8. Acceptance criteria and evidence

| Criterion | Verified outcome |
|---|---|
| Original dataset contains 200 records and covers the specified patient/doctor population. | 200 raw documents, 40 unique patient IDs, 5 unique doctor IDs. |
| Clean dataset retains all unique appointments with no duplicate copies. | 197 unique appointments; three exact copies removed. |
| Defined data quality issues are corrected; required fields and category rules pass repeated checks. | 31 retained documents corrected; recorded validation issues reduced to zero. |
| Basic retrieval, projection, sorting, counting and embedded-relationship queries run. | Eight actual MongoDB query outputs captured. |
| Reporting totals reconcile. | Doctor-level counts sum to 197; status and payment category counts also sum to 197. |
| Raw and cleaned data, cleaning steps and results are reproducible. | JSON data, documented generation, query pipelines, outputs and logs are included. |

See the [dataset description](01_Data/Dataset_Description.md), [data dictionary](01_Data/Data_Dictionary.md), [relationship model](02_Data_Model/Relationships.md), [validation and cleaning log](04_Data_Cleaning/Cleaning_Log.md), and [README](README.md) for execution details and evidence.
