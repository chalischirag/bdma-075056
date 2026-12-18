# Source and scope
- **Dataset:** Default of Credit Card Clients, donated by I-Cheng Yeh (UCI Machine Learning Repository, 2009).
- **Original source and licence:** https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients (CC BY 4.0; https://creativecommons.org/licenses/by/4.0/). DOI: https://doi.org/10.24432/C55S3H.
- **CSV mirror used:** https://www.kaggle.com/datasets/uciml/default-of-credit-card-clients-dataset
- **Coverage:** Taiwan; payment history and monetary amounts April–September 2005; default in the following month. Actual historical observations, not synthetic.
- **Unit:** one anonymised client ID, 30,000 clients, 25 original fields. Amounts in TWD, ages in years. No guarantee that the sample is representative of a modern portfolio.
- **Files:** Source_Data.csv (unchanged download), Raw_Data.json (integer parsing, with _id equal to ID), Cleaned_Data.zip (extract Cleaned_Data.json, reconstructed portable copy of approved embedded transformation). All refer to the same 30,000 clients, not separate source datasets. The actual Atlas evidence is in the validation and analysis folders.
- Original source credit is retained; JSON versions change the format and document structure, map undocumented demographics to unknown while preserving original codes, and convert the outcome to Boolean. Dataset and adaptations are distributed under CC BY 4.0; no endorsement implied.
- Source checksum is saved in 03_Data_Validation/outputs/source_to_atlas_reconciliation.json. The preparation script verifies all 25 source sums against actual Atlas results and selected transformed totals.

- The cleaned file is compressed losslessly for upload. SHA-256 of extracted Cleaned_Data.json: `b7c9abae0313bb545e35e7702603c3fa0684bee55099540ead64b17b0684eb1e`.
