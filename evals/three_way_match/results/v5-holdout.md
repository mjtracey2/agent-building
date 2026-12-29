| PO Number | Invoice Number | Exception Type | Expected Value | Actual Value | Evidence |
|---|---|---|---|---|---|
| PO-4042 | INV-304042 | Duplicate invoice | INV-304042 from Riverbend Packaging Inc. first appears in SET042 | INV-304042 from Riverbend Packaging Inc. appears again in SET045 | SET045: INV-304042 invoice number and vendor vs SET042: INV-304042 invoice number and vendor; same vendor and number, so the second copy is flagged |
| PO-4048 | INV-720048 | Price | $230.00 | $234.83 | SET048: INV-720048 unit price vs PO-4048 unit price; variance +2.10%, over the 2% tolerance |
| PO-4050 | INV-472050 | Vendor mismatch | Bluewater Janitorial Ltd. | Lakeshore Electrical Limited | SET050: INV-472050 vendor vs PO-4050 vendor and RR-7050 vendor; different company names, not an abbreviation or misspelling |
