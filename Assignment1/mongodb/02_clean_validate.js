// Run: mongosh mongodb://localhost:27017 mongodb/02_clean_validate.js
const dbx = db.getSiblingDB("AppointmentDB");
const allowedStatus = ["Booked","Completed","Cancelled","No-show"];
const allowedPayment = ["Paid","Pending","Refunded"];
const patientIds = new Set(dbx.patients.distinct("_id"));
const doctorIds = new Set(dbx.doctors.distinct("_id"));
const unresolvedPatients = dbx.appointments.find().toArray().filter(a=>!patientIds.has(a.patient_id)).length;
const unresolvedDoctors = dbx.appointments.find().toArray().filter(a=>!doctorIds.has(a.doctor_id)).length;
printjson({
 duplicatePatientIds:dbx.patients.aggregate([{$group:{_id:"$_id",n:{$sum:1}}},{$match:{n:{$gt:1}}}]).itcount(),
 duplicateDoctorIds:dbx.doctors.aggregate([{$group:{_id:"$_id",n:{$sum:1}}},{$match:{n:{$gt:1}}}]).itcount(),
 duplicateAppointmentIds:dbx.appointments.aggregate([{$group:{_id:"$_id",n:{$sum:1}}},{$match:{n:{$gt:1}}}]).itcount(),
 invalidAgeTypes:dbx.patients.countDocuments({age:{$not:{$type:"number"}}}),
 invalidAgeRanges:dbx.patients.countDocuments({$or:[{age:{$lt:1}},{age:{$gt:110}}]}),
 invalidStatuses:dbx.appointments.countDocuments({status:{$nin:allowedStatus}}),
 invalidPaymentStatuses:dbx.appointments.countDocuments({payment_status:{$nin:allowedPayment}}),
 invalidAppointmentDates:dbx.appointments.countDocuments({appointment_date:{$not:{$type:"date"}}}),
 missingPatientReferences:unresolvedPatients, missingDoctorReferences:unresolvedDoctors,
 optionalNullCities:dbx.patients.countDocuments({city:null})
});
