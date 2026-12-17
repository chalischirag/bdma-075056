"""Reproduce the synthetic raw dataset for BDMA Assignment 1.
Run: python3 Generate_Data.py
Outputs MongoDB Extended JSON in the same folder as this script.
No real patients or clinical information are used.
"""
import copy
import datetime as dt
import json
import random
from pathlib import Path

SEED = 75056
rng = random.Random(SEED)
OUT = Path(__file__).resolve().parent
SNAPSHOT = dt.date(2026, 11, 24)
FIRST_DAY = dt.date(2026, 11, 1)
LAST_DAY = dt.date(2026, 11, 30)

# Fictional identifiers and names.
first_names = [
    "Aarav", "Diya", "Vivaan", "Ananya", "Arjun", "Isha", "Aditya", "Meera",
    "Kabir", "Riya", "Ishaan", "Sanya", "Reyansh", "Tara", "Rohan", "Naina",
    "Dhruv", "Aditi", "Kunal", "Priya", "Varun", "Neha", "Ritvik", "Kavya",
    "Siddharth", "Avni", "Dev", "Anika", "Manav", "Pooja", "Yash", "Sara",
    "Nikhil", "Maya", "Akash", "Rhea", "Samar", "Kriti", "Aman", "Ira",
]
surnames = ["Sharma", "Gupta", "Verma", "Singh", "Mehta", "Rao", "Kapoor", "Jain"]
patients = [
    {
        "patientId": f"P{i+1:03}",
        "patientName": f"{name} {surnames[i % len(surnames)]}",
        "age": rng.randint(18, 75),
        "gender": "Male" if i % 2 == 0 else "Female",
    }
    for i, name in enumerate(first_names)
]
patients[38]["gender"] = "Other"
doctors = [
    ({"doctorId": "D001", "doctorName": "Dr. Asha Menon", "specialization": "General Medicine"}, 500),
    ({"doctorId": "D002", "doctorName": "Dr. Raghav Sethi", "specialization": "Dermatology"}, 700),
    ({"doctorId": "D003", "doctorName": "Dr. Kavita Bhatia", "specialization": "Orthopaedics"}, 800),
    ({"doctorId": "D004", "doctorName": "Dr. Sameer Desai", "specialization": "ENT"}, 650),
    ({"doctorId": "D005", "doctorName": "Dr. Leena Joshi", "specialization": "Ophthalmology"}, 750),
]

# 197 original appointments + three exact duplicate copies = 200 raw documents.
# All patients appear at least four times, and each doctor appears in November.
patient_indices = list(range(40))*4 + rng.choices(range(40), k=37)
doctor_indices = list(range(5))*39 + [0, 1]
rng.shuffle(patient_indices)
rng.shuffle(doctor_indices)
dates = [FIRST_DAY + dt.timedelta(days=i) for i in range(30)]
times = [f"{hour:02d}:{minute:02d}" for hour in range(9,18) for minute in (0,30)]
records = []
doctor_slots = set()
patient_slots = set()
for i, (p, d) in enumerate(zip(patient_indices, doctor_indices), 1):
    patient = patients[p]
    doctor, fee = doctors[d]
    while True:
        day, time = rng.choice(dates), rng.choice(times)
        ds = (day, time, d)
        ps = (day, time, p)
        if ds not in doctor_slots and ps not in patient_slots:
            doctor_slots.add(ds)
            patient_slots.add(ps)
            break
    if day > SNAPSHOT:
        status = "Scheduled"
    else:
        status = rng.choices(["Completed", "Cancelled", "No-show"], [78, 12, 10])[0]
    paid = status == "Completed" and rng.random() < 0.92
    records.append({
        "appointmentId": f"A{i:04}",
        "patient": copy.deepcopy(patient),
        "doctor": copy.deepcopy(doctor),
        "appointmentDate": {"$date": day.isoformat() + "T00:00:00.000Z"},
        "appointmentTime": time,
        "appointmentStatus": status,
        "visitType": "New",
        "consultationFee": fee,
        "paymentStatus": "Paid" if paid else "Unpaid",
        "paymentMode": rng.choice(["cash", "UPI", "card"]) if paid else None,
    })

# Visit type reflects completed prior visits with the same doctor.
visited = set()
for r in sorted(records, key=lambda r: (r["appointmentDate"]["$date"], r["appointmentTime"])):
    pair = (r["patient"]["patientId"], r["doctor"]["doctorId"])
    r["visitType"] = "Follow-up" if pair in visited else "New"
    if r["appointmentStatus"] == "Completed":
        visited.add(pair)

# Select distinct rows for each issue; duplicate source rows are left pristine.
# Retain valid matching patient/doctor records for reliable correction.
used = set()
def take(n, predicate=lambda r: True):
    choices = [i for i, r in enumerate(records) if i not in used and predicate(r)]
    selected = rng.sample(choices, n)
    used.update(selected)
    return selected

for i in take(4):
    # Null and absent values are both intentionally represented.
    if len([r for r in records if r["patient"].get("age") is None]) < 2:
        records[i]["patient"]["age"] = None
    else:
        del records[i]["patient"]["age"]
for i in take(5):
    records[i]["consultationFee"] = str(records[i]["consultationFee"])
for i in take(6):
    records[i]["appointmentStatus"] = records[i]["appointmentStatus"].lower()
for i in take(3):
    records[i]["consultationFee"] *= -1
for j, i in enumerate(take(4)):
    day = dt.date.fromisoformat(records[i]["appointmentDate"]["$date"][:10])
    records[i]["appointmentDate"] = day.strftime("%d/%m/%Y") if j < 2 else day.isoformat()
for i in take(2):
    records[i]["doctor"]["doctorName"] += "x"
for i in take(3, lambda r: r["paymentStatus"] == "Unpaid"):
    records[i]["paymentMode"] = rng.choice(["cash", "UPI", "card"])
for i in take(4):
    records[i]["patient"]["patientName"] = " " + records[i]["patient"]["patientName"] + " "
for i in take(3):
    records.append(copy.deepcopy(records[i]))

# Generator-level integrity checks, not MongoDB validation results.
assert len(records) == 200
assert len({r["appointmentId"] for r in records}) == 197
assert len({r["patient"]["patientId"] for r in records}) == 40
assert len({r["doctor"]["doctorId"] for r in records}) == 5
assert all(r["paymentMode"] in {"cash", "UPI", "card", None} for r in records)
assert all(
    any(r["patient"]["patientId"] == p["patientId"] and r["patient"].get("age") == p["age"] for r in records)
    for p in patients
)
assert all(
    any(r["doctor"] == doc and r["consultationFee"] == fee for r in records)
    for doc, fee in doctors
)
assert sum(r["patient"].get("age") is None for r in records) == 4
assert sum(isinstance(r["consultationFee"],str) for r in records) == 5
assert sum(isinstance(r["consultationFee"],int) and r["consultationFee"] < 0 for r in records) == 3
assert sum(isinstance(r["appointmentDate"],str) for r in records) == 4
assert sum(r["appointmentStatus"] not in {"Completed","Cancelled","No-show","Scheduled"} for r in records) == 6
assert sum(r["doctor"]["doctorName"].endswith("x") for r in records) == 2
assert sum(r["paymentStatus"] == "Unpaid" and r["paymentMode"] is not None for r in records) == 3
assert sum(r["patient"]["patientName"] != r["patient"]["patientName"].strip() for r in records) == 4

rng.shuffle(records)
(OUT / "Raw_Data.json").write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")
print("200 raw records | 197 unique appointments | 40 patient IDs | 5 doctor IDs")
print("All planned issue counts verified by generator assertions.")
