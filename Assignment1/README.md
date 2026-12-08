# Assignment 1 – Clinic Appointment Management System (MongoDB)

**Student ID:** BDMA-075056  
**Domain:** Clinic appointment scheduling  
**Database:** `AppointmentDB`  
**Collections:** `patients`, `doctors`, `appointments`

## 1. Project overview
This project models a clinic appointment workflow. One patient can book many appointments and one doctor can attend many appointments. Each appointment refers to exactly one patient and one doctor.

**Synthetic-data notice:** All names, contact numbers, doctors and appointment details are fictional academic sample data. They do not represent real people or medical records and must not be used to contact anyone or make medical decisions.

## 2. Dataset creation and reproducibility
- 20 patient documents, 8 doctor documents and 39 valid appointment documents.
- `data/raw_dataset.json` contains deliberate data-quality issues and one duplicate (41 appointment rows).
- `data/clean_dataset.json` contains the cleaned dataset.
- `scripts/generate_dataset.py` recreates both fixtures using Python's standard library and deterministic generation rules.

Run from this folder:
```bash
python scripts/generate_dataset.py
```

## 3. Document model and relationships
- `patients`: one document represents one patient; `_id` is the patient key.
- `doctors`: one document represents one doctor; `_id` is the doctor key.
- `appointments`: one document represents one booking; `_id` is the appointment key. `patient_id` references `patients._id`; `doctor_id` references `doctors._id`.

Cardinality: patients 1 → many appointments; doctors 1 → many appointments. Appointment references one patient and one doctor.

**Referenced vs embedded:** Patient and doctor profiles are referenced from appointments rather than embedded. This avoids repeating reusable profiles in every booking and allows a profile update in one place. Appointment-specific date/status/payment fields stay in the appointment document. See `docs/relationships.md`.

## 4. Data dictionary
`docs/data_dictionary.csv` documents each field's meaning, type, units/allowed values and whether missing values are valid. The patient's city is optional; other listed fields are required.

## 5. Cleaning and validation
The raw fixture deliberately contains:
1. P003 age stored as string `"28"` rather than number.
2. A003 status stored as lowercase `"booked"`.
3. A040 references non-existent doctor D099.
4. A001 appears twice.

The import process converts the age to a number, standardises status, removes the duplicate and removes the broken-reference appointment. The optional null city for P020 is retained. See `docs/cleaning_validation_log.md` and `mongodb/02_clean_validate.js`.

## 6. Run in MongoDB Compass
1. Install MongoDB Community Server and MongoDB Compass.
2. Connect Compass to `mongodb://localhost:27017`.
3. Open the built-in MongoDB shell (mongosh) in Compass, or open a terminal in this folder.
4. Run these scripts from the `Assignment1` directory:

```bash
mongosh mongodb://localhost:27017 mongodb/01_setup_import.js
mongosh mongodb://localhost:27017 mongodb/02_clean_validate.js
mongosh mongodb://localhost:27017 mongodb/03_queries.js
```

The setup script recreates only the assignment's collections, imports the raw fixture, converts dates to BSON Date, cleans appointment records and inserts 39 valid appointments. It is safe to rerun.

## 7. Queries demonstrated
The query script includes filters, projection, sorting, counts, specialty filtering, date-range filtering, two `$lookup` stages, grouping and reference-integrity checks. Expected counts and explanations are in `outputs/query_outputs.md`.

## 8. Submission checklist
- Dataset and reproducible generation script: `data/`, `scripts/`
- Sample documents: `docs/sample_documents.md`
- Data dictionary: `docs/data_dictionary.csv`
- Relationship explanation/diagram: `docs/relationships.md`
- Cleaning/validation log: `docs/cleaning_validation_log.md`
- MongoDB commands: `mongodb/`
- Expected outputs and interpretations: `outputs/query_outputs.md`

## 9. Conclusion
The project demonstrates how to organise related clinic appointment data in MongoDB, validate and clean records, and retrieve relationship-aware results using aggregation and `$lookup`.
