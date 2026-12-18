# Embedded relationships
![Document relationship diagram](ER_Diagram.png)

One client document represents one source row. Its customer information is one embedded object (1:1) and monthlyHistory is one embedded array with exactly six entries (1:6). The month and parent client ID logically identify a history entry. No separate customer/monthly collection or lookup is needed. The default outcome belongs to the parent client, so unwinding history must not count that outcome six times when computing client default rates.

Raw and cleaned collections are versions of one dataset, linked by the same unique ID. The chart-ready collections are aggregated outputs, not new source entities. P13 verifies exact document matches across all 30,000 IDs; P01–P12 verify month completeness, order and types. No external foreign keys exist.

Extract [Cleaned_Data.zip](../01_Data/Cleaned_Data.zip) and see the first object of Cleaned_Data.json for the complete real example. All values are anonymised source records, not invented.
