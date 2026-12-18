# Data dictionary
Raw source fields are parsed exactly as integers. Missing values were not observed; an absent required value is invalid, not zero. Unknown categorical labels represent undocumented source codes, not nulls. Negative bills are retained (possible credits or adjustments, actual cause unknown).

| Original CSV field | Cleaned path | BSON / meaning and domain |
|---|---|---|
| ID | _id, clientId | Integer; unique client ID 1–30,000 |
| LIMIT_BAL | creditLimit | Positive integer, approved limit in TWD |
| SEX | customer.gender | Integer source code: 1 male, 2 female |
| EDUCATION | customer.educationCode, customer.education | Integer code and string label: 1 graduate_school, 2 university, 3 high_school, 4 other; 0/5/6 unknown |
| MARRIAGE | customer.maritalStatusCode, customer.maritalStatus | Integer code and string label: 1 married, 2 single, 3 other; 0 unknown |
| AGE | customer.age | Integer years; observed 21–79 |
| PAY_0, PAY_2, PAY_3, PAY_4, PAY_5, PAY_6 | monthlyHistory[].repaymentStatus | Integer; Sep, Aug, Jul, Jun, May, Apr respectively. Observed -2 to 8; positive indicates recorded delay in months. -1 documented as pay duly; -2 and 0 not fully documented in source. Do not infer all nonpositive codes mean on-time payment. |
| BILL_AMT1–BILL_AMT6 | monthlyHistory[].billAmount | Signed integer TWD; Sep to Apr statement amount, not realised loss |
| PAY_AMT1–PAY_AMT6 | monthlyHistory[].paymentAmount | Nonnegative integer TWD; Sep to Apr payment amounts |
| default.payment.next.month | defaultNextMonth | Boolean; 1 true, 0 false; subsequent-month default (source label, not newly calculated) |
| Derived month label | monthlyHistory[].month | String YYYY-MM, six unique ordered months 2005-04 through 2005-09 |
| Derived currency | currency | String TWD, constant |
| Derived embedded containers | customer, monthlyHistory | Object and array of six objects; no independent entity collections |

Source data uses a literal dotted default label; access via $getField with $literal in MongoDB. The cleaned model avoids dotted field names. Zero monetary amounts are genuine recorded values, not missing.
