// Optional equivalent of the executed Atlas import, for a fresh MongoDB database.
// Run from the assignment1 directory in an already authenticated mongosh session:
// load("07_Scripts/Import_Data.js")
// No credentials are stored. Refuses any existing raw collection.
const fs = require("fs");
const clinic = db.getSiblingDB("ClinicDB");
if (clinic.getCollectionNames().includes("appointments_raw")) {
  throw new Error("appointments_raw already exists; use a fresh database or stop.");
}
const records = EJSON.parse(fs.readFileSync("01_Data/Raw_Data.json", "utf8"));
if (!Array.isArray(records) || records.length !== 200) throw new Error("Unexpected source count");
clinic.createCollection("appointments_raw");
const inserted = clinic.appointments_raw.insertMany(records);
printjson({ insertedCount: Object.keys(inserted.insertedIds).length, totalRecords: clinic.appointments_raw.countDocuments({}) });
