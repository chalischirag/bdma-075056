#!/usr/bin/env python3
"""Recreate synthetic clinic appointment fixtures using Python standard library only."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)
patient_rows = [
("P001","Aarav Mehta",24,"Male","9876501001","Gurugram"),("P002","Ananya Kapoor",31,"Female","9876501002","Delhi"),
("P003","Rahul Sharma",28,"Male","9876501003","Gurugram"),("P004","Priya Verma",26,"Female","9876501004","Faridabad"),
("P005","Ishaan Gupta",42,"Male","9876501005","Noida"),("P006","Meera Nair",35,"Female","9876501006","Gurugram"),
("P007","Kabir Malhotra",19,"Male","9876501007","Delhi"),("P008","Sara Khan",29,"Female","9876501008","Gurugram"),
("P009","Vivaan Rao",53,"Male","9876501009","Noida"),("P010","Diya Bansal",22,"Female","9876501010","Faridabad"),
("P011","Arjun Singh",47,"Male","9876501011","Gurugram"),("P012","Aisha Thomas",38,"Female","9876501012","Delhi"),
("P013","Rohan Joshi",33,"Male","9876501013","Noida"),("P014","Kavya Iyer",27,"Female","9876501014","Gurugram"),
("P015","Aditya Jain",61,"Male","9876501015","Delhi"),("P016","Nisha Reddy",44,"Female","9876501016","Faridabad"),
("P017","Dev Khanna",36,"Male","9876501017","Gurugram"),("P018","Tara Das",25,"Female","9876501018","Noida"),
("P019","Manav Sethi",57,"Male","9876501019","Delhi"),("P020","Ira Chawla",30,"Female","9876501020",None)]
patients=[dict(_id=r[0],name=r[1],age=r[2],gender=r[3],phone=r[4],city=r[5]) for r in patient_rows]
doctors=[
dict(_id="D001",name="Dr. Amit Sharma",specialization="Cardiology",experience_years=12,consultation_fee_inr=800),
dict(_id="D002",name="Dr. Neha Kapoor",specialization="Dermatology",experience_years=8,consultation_fee_inr=600),
dict(_id="D003",name="Dr. Vikram Rao",specialization="Orthopedics",experience_years=15,consultation_fee_inr=900),
dict(_id="D004",name="Dr. Pooja Mehta",specialization="Pediatrics",experience_years=9,consultation_fee_inr=700),
dict(_id="D005",name="Dr. Sameer Khan",specialization="Neurology",experience_years=11,consultation_fee_inr=1000),
dict(_id="D006",name="Dr. Ritu Nair",specialization="General Medicine",experience_years=6,consultation_fee_inr=500),
dict(_id="D007",name="Dr. Karan Gupta",specialization="ENT",experience_years=10,consultation_fee_inr=650),
dict(_id="D008",name="Dr. Simran Iyer",specialization="Gynecology",experience_years=13,consultation_fee_inr=850)]
statuses=["Booked","Completed","Cancelled","No-show"]; payments=["Paid","Pending","Refunded"]
appointments=[]
for i in range(1,41):
    p=patients[((i*7)-1)%20]; d=doctors[(i-1)%8]
    day=1+((i-1)%20); hour=9+((i-1)%8)
    appointments.append(dict(_id=f"A{i:03d}",patient_id=p["_id"],doctor_id=d["_id"],
        appointment_date=f"2026-12-{day:02d}T{hour:02d}:00:00.000Z",
        status=statuses[(i-1)%4],payment_status=payments[(i-1)%3]))
raw={"patients":[p.copy() for p in patients],"doctors":[d.copy() for d in doctors],"appointments":[a.copy() for a in appointments]}
raw["patients"][2]["age"]="28"; raw["appointments"][2]["status"]="booked"
raw["appointments"][39]["doctor_id"]="D099"; raw["appointments"].append(raw["appointments"][0].copy())
clean={"patients":[p.copy() for p in patients],"doctors":[d.copy() for d in doctors],
       "appointments":[a.copy() for a in appointments if a["_id"]!="A040"]}
clean["patients"][2]["age"]=28; clean["appointments"][2]["status"]="Booked"
(DATA/"raw_dataset.json").write_text(json.dumps(raw,indent=2)+"\n",encoding="utf-8")
(DATA/"clean_dataset.json").write_text(json.dumps(clean,indent=2)+"\n",encoding="utf-8")
print("Raw rows: 20 patients, 8 doctors, 41 appointment rows")
print("Clean rows: 20 patients, 8 doctors, 39 appointments")
