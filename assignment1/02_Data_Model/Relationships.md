# Clinic appointment relationships and model
**BDMA Assignment 1 | Chirag Chalisgaonkar | 075056 | BDA07 Section K**

![Logical relationships and embedded MongoDB document model](ER_Diagram.png)

## Logical entity relationships
| Entity | Identifier | Relationship | Meaning |
|---|---|---|---|
| Patient | patient.patientId | Patient 1 : N Appointment | A patient can book multiple appointments; each appointment has exactly one patient. |
| Doctor | doctor.doctorId | Doctor 1 : N Appointment | A doctor can attend multiple appointments; each appointment has exactly one doctor. |
| Appointment | appointmentId | Each appointment links one patient and one doctor | The appointment records time, status, visit type, quote and payment. |

Patients and doctors have a conceptual many-to-many relationship through appointments. These are **logical** relationships; no separate patients or doctors collections exist. The two MongoDB collections are raw and cleaned versions of the same dataset, not related entities.

## Physical MongoDB document design
One document represents one appointment. Patient and doctor objects are embedded directly in the parent appointment. MongoDB automatically assigns the technical _id; appointmentId is the business key verified unique in the cleaned dataset. Patient and doctor IDs repeat by design, not as duplicates of appointments.

Embedding allows patient appointment history and doctor schedules to be retrieved using dot notation (e.g., patient.patientId and doctor.doctorId) without joins or $lookup. The benefit is straightforward retrieval of related data from one collection. The trade-off is duplicated patient/doctor attributes across appointments and the possibility of inconsistencies; the validation checked repeated identifiers, names, ages, genders and specialties. An update to a patient or doctor master attribute would require updating all intended copies, or designing a referenced master collection in a larger system. There are no external foreign-key links to check in this assignment. The 197 cleaned appointments contain 40 distinct patient IDs and five doctor IDs.

## Actual sample cleaned document (MongoDB export)

```json
{
  "appointmentId": "A0001",
  "patient": {
    "patientId": "P040",
    "patientName": "Ira Jain",
    "age": 32,
    "gender": "Female"
  },
  "doctor": {
    "doctorId": "D004",
    "doctorName": "Dr. Sameer Desai",
    "specialization": "ENT"
  },
  "appointmentDate": {
    "$date": "2026-11-18T00:00:00.000Z"
  },
  "appointmentTime": "17:00",
  "appointmentStatus": "Completed",
  "visitType": "Follow-up",
  "consultationFee": 650,
  "paymentStatus": "Paid",
  "paymentMode": "card"
}
```

The export excludes the system-generated _id. A fresh import creates a new _id automatically.
