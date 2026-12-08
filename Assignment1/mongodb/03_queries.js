// Run: mongosh mongodb://localhost:27017 mongodb/03_queries.js
const dbx = db.getSiblingDB("AppointmentDB");
print("\n1. Filter: booked appointments");
printjson(dbx.appointments.find({status:"Booked"}).toArray());
print("\n2. Projection: patient names and cities");
printjson(dbx.patients.find({}, {name:1,city:1,_id:0}).toArray());
print("\n3. Sort: earliest appointments first");
printjson(dbx.appointments.find({}, {patient_id:1,doctor_id:1,appointment_date:1}).sort({appointment_date:1}).limit(10).toArray());
print("\n4. Count: completed appointments");
print("Completed = "+dbx.appointments.countDocuments({status:"Completed"}));
print("\n5. Filter doctors by specialty");
printjson(dbx.doctors.find({specialization:"Cardiology"}).toArray());
print("\n6. Date range: 1–10 December 2026");
printjson(dbx.appointments.find({appointment_date:{$gte:new Date("2026-12-01T00:00:00Z"),$lt:new Date("2026-12-11T00:00:00Z")}}).sort({appointment_date:1}).toArray());
print("\n7. Relationship-aware query: appointment with patient and doctor");
printjson(dbx.appointments.aggregate([
 {$match:{_id:"A001"}},
 {$lookup:{from:"patients",localField:"patient_id",foreignField:"_id",as:"patient"}},
 {$lookup:{from:"doctors",localField:"doctor_id",foreignField:"_id",as:"doctor"}},
 {$project:{_id:1,appointment_date:1,status:1,payment_status:1,
  patient_name:{$arrayElemAt:["$patient.name",0]},doctor_name:{$arrayElemAt:["$doctor.name",0]},
  specialization:{$arrayElemAt:["$doctor.specialization",0]}}}
]).toArray());
print("\n8. Group appointment counts by status");
printjson(dbx.appointments.aggregate([{$group:{_id:"$status",total:{$sum:1}}},{$sort:{_id:1}}]).toArray());
print("\n9. Group appointment counts by doctor");
printjson(dbx.appointments.aggregate([
 {$group:{_id:"$doctor_id",total:{$sum:1}}},
 {$lookup:{from:"doctors",localField:"_id",foreignField:"_id",as:"doctor"}},
 {$project:{_id:0,doctor_id:"$_id",doctor_name:{$arrayElemAt:["$doctor.name",0]},total:1}},
 {$sort:{doctor_id:1}}
]).toArray());
print("\n10. Integrity: unresolved references");
const pids=new Set(dbx.patients.distinct("_id")), dids=new Set(dbx.doctors.distinct("_id"));
const all=dbx.appointments.find().toArray();
printjson({missingPatientReferences:all.filter(a=>!pids.has(a.patient_id)).length,
 missingDoctorReferences:all.filter(a=>!dids.has(a.doctor_id)).length});
