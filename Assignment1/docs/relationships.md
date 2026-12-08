# Relationships and document design

```mermaid
erDiagram
  PATIENTS ||--o{ APPOINTMENTS : books
  DOCTORS ||--o{ APPOINTMENTS : attends
  PATIENTS { string _id PK; string name; int age; string city }
  DOCTORS { string _id PK; string name; string specialization }
  APPOINTMENTS { string _id PK; string patient_id FK; string doctor_id FK; date appointment_date; string status }
```

| Relationship | Cardinality | Reference |
|---|---|---|
| Patient → appointments | One-to-many | appointments.patient_id → patients._id |
| Doctor → appointments | One-to-many | appointments.doctor_id → doctors._id |
| Appointment → patient | Many-to-one | patient_id |
| Appointment → doctor | Many-to-one | doctor_id |

Patient and doctor profiles are referenced, not embedded. This avoids repeating profile details in every appointment. Appointment-specific details remain in the appointment document. MongoDB `$lookup` retrieves related records when required.
