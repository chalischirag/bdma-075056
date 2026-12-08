// Run from Assignment1 folder: mongosh mongodb://localhost:27017 mongodb/01_setup_import.js
const dbx = db.getSiblingDB("AppointmentDB");
const fs = require("fs");
const raw = JSON.parse(fs.readFileSync("data/raw_dataset.json", "utf8"));
["patients","doctors","appointments","raw_appointments"].forEach(n => dbx[n].drop());
dbx.patients.insertMany(raw.patients);
// Correct the intentionally inconsistent age type in patient P003.
dbx.patients.updateOne({_id:"P003", age:"28"}, {$set:{age:28}});
dbx.doctors.insertMany(raw.doctors);
dbx.raw_appointments.insertMany(raw.appointments.map(a => ({...a, appointment_date:new Date(a.appointment_date)})));
const patientIds = new Set(dbx.patients.distinct("_id"));
const doctorIds = new Set(dbx.doctors.distinct("_id"));
const seen = new Set(), cleaned = [];
dbx.raw_appointments.find().forEach(a => {
  if (seen.has(a._id)) return;
  seen.add(a._id);
  if (!patientIds.has(a.patient_id) || !doctorIds.has(a.doctor_id)) return;
  if (String(a.status).toLowerCase() === "booked") a.status = "Booked";
  cleaned.push(a);
});
dbx.appointments.insertMany(cleaned);
printjson({patients:dbx.patients.countDocuments(),doctors:dbx.doctors.countDocuments(),
 rawAppointmentRows:dbx.raw_appointments.countDocuments(),cleanAppointments:dbx.appointments.countDocuments()});
