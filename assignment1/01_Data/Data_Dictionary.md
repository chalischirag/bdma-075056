# Clinic appointments — data dictionary
BDMA Assignment 1 | Chirag Chalisgaonkar | 075056 | BDA07 Section K

One document represents one scheduled appointment at a fictional clinic. All field rules describe the intended clean dataset, not necessarily the intentionally imperfect raw source. Sources, generation assumptions and reproduction instructions are documented in the generation notes. Categorical fields are BSON strings; categories are case-sensitive.

| Field path | Meaning | Intended BSON type | Allowed values / unit | Required / null rule |
|---|---|---|---|---|
| _id | MongoDB document identity | ObjectId | Auto-generated on insert; unique | Required; non-null |
| appointmentId | Business appointment identity | string | A followed by four digits; unique after deduplication | Required; non-null |
| patient | Embedded patient details | object | One patient per appointment | Required; non-null |
| patient.patientId | Stable patient identity | string | P001–P040 | Required; non-null |
| patient.patientName | Fictional patient name | string | Nonblank, trimmed, consistent per patient ID | Required; non-null |
| patient.age | Patient age | int | 18–75 years (simulated adult cohort) | Required; non-null |
| patient.gender | Gender | string (categorical) | Male, Female, Other | Required; non-null |
| doctor | Embedded doctor details | object | One doctor per appointment | Required; non-null |
| doctor.doctorId | Stable doctor identity | string | D001–D005 | Required; non-null |
| doctor.doctorName | Fictional doctor name | string | Nonblank, trimmed, consistent per doctor ID | Required; non-null |
| doctor.specialization | Medical department | string (categorical) | General Medicine, Dermatology, Orthopaedics, ENT, Ophthalmology | Required; non-null |
| appointmentDate | Scheduled calendar date | date | 1–30 November 2026, midnight UTC date-only encoding | Required; non-null |
| appointmentTime | Scheduled local appointment time | string | HH:MM; IST; 09:00–17:30 at 30-minute intervals | Required; non-null |
| appointmentStatus | Appointment outcome | string (categorical) | Completed, Cancelled, No-show, Scheduled | Required; non-null |
| visitType | Visit classification | string (categorical) | New, Follow-up (in-period history with same doctor) | Required; non-null |
| consultationFee | Quoted consultation fee, not actual revenue | int | Positive INR amount; fixed by doctor in this simulation | Required; non-null |
| paymentStatus | Whether the fee was paid | string (categorical) | Paid, Unpaid | Required; non-null |
| paymentMode | Channel of actual payment | string (categorical) or null | cash, UPI, card; null if unpaid | Field required; null only when unpaid |

## Cross-field rules
- A doctor or patient cannot have two distinct appointments on the same date and time.
- Snapshot is end of 24 November 2026; later appointments are Scheduled; earlier or same-day appointments have a recorded outcome.
- Only completed appointments can be paid. Paid appointments must have a permitted payment mode. Unpaid appointments must have null paymentMode.
- In this generated model, a doctor ID has one name, specialty and fee; a patient ID has one consistent name, age and gender. Fixed fees by ID D001–D005: INR 500, 700, 800, 650, 750.
- No foreign-key references to external entities exist: patient and doctor details are embedded. Repeated identities are checked for consistency across documents.
