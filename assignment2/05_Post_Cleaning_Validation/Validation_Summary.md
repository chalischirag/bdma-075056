# Post-cleaning validation
P01–P12 on credit_clients_cleaned: 30,000 clients, no duplicate IDs, invalid client IDs, age, gender, labels, currency, limits, default types, history lengths, month sequences or monthly values. 180,000 entries; 30,000 per month. 345 unknown education and 54 unknown marital labels are intentional; ambiguous codes and atypical balances remain unchanged.

P13 on credit_clients_raw reconstructs each expected cleaned document and checks the target by ID: 30,000 exact matches, no missing or multiple matches. Both collections retain 30,000 clients. Both BP01 and BP02 have 100% client coverage; the BP02 mean uses 29,410 nonnegative September records. See actual Atlas responses in outputs/.
