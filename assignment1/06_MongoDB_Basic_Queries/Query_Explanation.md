# Basic MongoDB queries — execution and interpretation
Chirag Chalisgaonkar | 075056 | BDA07 Section K

All queries were executed on ClinicDB.appointments_cleaned in MongoDB Atlas. Open the same collection in Compass. In the Documents tab, enter the Filter, Project, Sort and Limit values from the JSON query definitions; click Find. For the aggregate queries, use the Aggregations text editor and paste the pipeline array. The output JSON contains actual MongoDB results. Limits are for sample display only.

| ID | MongoDB concept | Question / action | Actual output and interpretation |
|---|---|---|---|
| Q01 | Filter | Find completed appointments | 111 matches; the first 5 by appointment ID are displayed. |
| Q02 | Projection | Display appointment ID, patient ID, doctor name and fee only | 197 eligible records; 5 samples displaying selected fields. |
| Q03 | Filtering and sorting | Find scheduled appointments, earliest date/time first | 43 matches; first 5 from 25 November onwards shown (relative to simulated 24 November reporting date). |
| Q04 | Count | Count all completed appointments | 111; reconciles with Q01 and final validation. |
| Q05 | Embedded document query | Retrieve patient P006's appointment history | 4 records; 3 completed and 1 scheduled; multiple doctors, same patient ID. |
| Q06 | Compound embedded filter | Locate scheduled appointments for doctor D003 | 9 scheduled appointments; related patient IDs available in the same document. |
| Q07 | Group and count | Count all appointments by doctor and specialty | D001 40, D002 40, D003 39, D004 39, D005 39. Sum = 197. |
| Q08 | Compound filter, comparison, projection, sort | Find paid UPI appointments with quoted fee at least INR 700 | 28 matches; 5 highest-fee records displayed. This is a filtered appointment count, not revenue. |

## Key syntax
- Filter is a JSON condition, e.g. `{"appointmentStatus":"Completed"}`.
- Projection uses 1 to show a field and 0 to omit MongoDB's default _id. Avoid mixing inclusion and exclusion other than _id.
- Sort uses 1 for ascending and -1 for descending. Appointment ID breaks ties for reproducible results.
- Limit constrains displayed result rows, not the total number of matches.
- Dot notation accesses an embedded object, e.g. `{"patient.patientId":"P006"}`.
- A count aggregation matches documents first, then counts them. A group aggregation groups by doctor ID, doctor name and specialty then adds one for each appointment.
- Results apply only to the fictional dataset, not real clinic performance.

## Work log
Completed relationship diagram and embedded model explanation; ran Q01–Q08; saved executable JSON definitions and actual outputs; verified count agreement and doctor-level reconciliation. No data modifications were made in this stage. Repository packaging and README are complete; GitHub submission is pending.
