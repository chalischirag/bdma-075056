"""Recreate portable JSON arrays from the original CSV; no DB credentials needed."""
from pathlib import Path
import csv,json,decimal,hashlib
root=Path(__file__).resolve().parents[1]
data=root/'01_Data'
source=data/'Source_Data.csv'
def integer(v):
    d=decimal.Decimal(v)
    assert d.is_finite() and d==d.to_integral_value()
    return int(d)
with source.open(newline='',encoding='utf-8-sig') as f:
    raw=[{k:integer(v) for k,v in row.items()} for row in csv.DictReader(f)]
assert len(raw)==30000 and len({x['ID'] for x in raw})==30000
education={1:'graduate_school',2:'university',3:'high_school',4:'other'}
marital={1:'married',2:'single',3:'other'}
clean=[]
for x in raw:
    x['_id']=x['ID']
    history=[]
    for month,idx,pay in [(4,6,6),(5,5,5),(6,4,4),(7,3,3),(8,2,2),(9,1,0)]:
        history.append(dict(month=f'2005-{month:02}',repaymentStatus=x[f'PAY_{pay}'],billAmount=x[f'BILL_AMT{idx}'],paymentAmount=x[f'PAY_AMT{idx}']))
    clean.append(dict(_id=x['ID'],clientId=x['ID'],customer=dict(age=x['AGE'],gender=x['SEX'],education=education.get(x['EDUCATION'],'unknown'),educationCode=x['EDUCATION'],maritalStatus=marital.get(x['MARRIAGE'],'unknown'),maritalStatusCode=x['MARRIAGE']),creditLimit=x['LIMIT_BAL'],currency='TWD',monthlyHistory=history,defaultNextMonth=x['default.payment.next.month']==1))
for name,rows in [('Raw_Data.json',raw),('Cleaned_Data.json',clean)]:
    with (data/name).open('w') as f:
        f.write('[\n')
        for i,row in enumerate(rows):
            if i:f.write(',\n')
            f.write(json.dumps(row,separators=(',',':')))
        f.write('\n]\n')
# Compare every source column checksum to actual raw Atlas reconciliation.
ref=json.loads((root/'03_Data_Validation/outputs/source_to_atlas_reconciliation.json').read_text())
assert hashlib.sha256(source.read_bytes()).hexdigest()==ref['sourceSHA256']
for field in ref['columnChecks']:
    assert sum(x[field['field']] for x in raw)==field['atlasSum']
assert sum(x['defaultNextMonth'] for x in clean)==6636
assert sum(len(x['monthlyHistory']) for x in clean)==180000
assert sum(x['customer']['education']=='unknown' for x in clean)==345
assert sum(x['customer']['maritalStatus']=='unknown' for x in clean)==54
assert sum(max(x['monthlyHistory'][-1]['billAmount'],0) for x in clean if x['defaultNextMonth'])==321953609
print('Verified: original source checksum, all 25 column sums vs Atlas, 30,000 raw/clean clients, 180,000 histories, 6,636 defaults, category and billed-amount checks.')
