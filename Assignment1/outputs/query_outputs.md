# Expected query outputs and interpretation

These are expected values calculated from the clean fixture, not screenshots from a live MongoDB session.

| Query | Expected result |
|---|---:|
| Patients | 20 |
| Doctors | 8 |
| Clean appointments | 39 |
| Booked appointments | 10 |
| Completed appointments | 10 |
| Cancelled appointments | 10 |
| No-show appointments | 9 |
| Unresolved patient references | 0 |
| Unresolved doctor references | 0 |

## Relationship-aware example
Appointment A001 references patient P007 (Kabir Malhotra) and doctor D001 (Dr. Amit Sharma). The two `$lookup` stages attach the matching patient and doctor documents to the appointment.

## How to interpret the queries
- `find()` filters documents.
- Projection selects fields to display.
- `sort()` orders appointments chronologically.
- `countDocuments()` returns the number of matching records.
- `$lookup` joins related collections using their identifier fields.
- `$group` summarises appointment counts by status or doctor.

Run `mongodb/03_queries.js` to see actual output in mongosh. MongoDB may format date values differently in its shell display.
