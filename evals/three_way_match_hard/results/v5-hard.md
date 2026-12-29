# Haiku 5.5 Medium

| PO Number | Invoice Number | Exception Type | Expected Value | Actual Value | Evidence |
|---|---|---|---|---|---|
| PO-6001 | INV-52001 | Needs review | $120.00 (PO-6001 unit price) | Blank (INV-52001 unit price) | SET101: INV-52001 unit price is blank. Open the invoice and confirm the unit price against PO-6001 unit price $120.00. |
| PO-6002 | INV-52002 | Price | $200.00 (PO-6002 unit price) | $204.20 (INV-52002 unit price) | SET102: INV-52002 unit price vs PO-6002 unit price. Variance +2.10%, above the 2% tolerance. |
| PO-6003 | INV4817 | Duplicate invoice | Unique (first use: INV-004817, SET103, Ironwood Fasteners Inc.) | INV4817 (SET107, Ironwood Fasteners Inc.) | SET107: INV4817 invoice number vs SET103: INV-004817 invoice number. Same vendor and same number after ignoring the dash and leading zeros. Second copy flagged. |
| PO-6004 | INV-52004 | Needs review | Lakeshore Electrical Limited (PO-6004 vendor; RR-8004 vendor matches) | Lakeshore Electical Limited (INV-52004 vendor) | SET104: INV-52004 vendor vs PO-6004 vendor. "Electical" looks like a misspelling of "Electrical". Confirm the vendor name on the invoice. |
| PO-6005 | INV-52005 | Needs review | 110 (PO-6005 ordered quantity) | Blank (RR-8005 quantity received) | SET105: RR-8005 quantity received is blank. Open the receiving report and confirm the received quantity against PO-6005 ordered 110 and INV-52005 billed 110. |
| PO-6008 | INV-52008 | Needs review | Bluewater Janitorial Ltd. (PO-6008 vendor) | Blank (RR-8008 vendor) | SET108: RR-8008 vendor is blank. Open the receiving report and confirm the vendor against PO-6008 and INV-52008 (Bluewater Janitorial Ltd.). |
| PO-6009 | INV-52009 | Vendor mismatch | Maple Crest Industrial Corp. (PO-6009 vendor) | Maple Ridge Industrial Corp. (INV-52009 vendor) | SET109: INV-52009 vendor vs PO-6009 vendor. "Crest" and "Ridge" are different words, not a spelling variant. |
| PO-6011 | INV-52011 | Needs review | 95 (PO-6011 ordered quantity; RR-8011 received 95) | Blank (INV-52011 quantity billed) | SET111: INV-52011 quantity is blank. Open the invoice and confirm the billed quantity against PO-6011 and RR-8011 (95). |
| PO-6013 | INV-52013 | Quantity | Ordered 130 (PO-6013 quantity) | Received 122 (RR-8013); Billed 130 (INV-52013 quantity) | SET113: PO-6013 ordered 130 vs RR-8013 received 122 vs INV-52013 billed 130. Received is 8 units short of ordered and billed. |
| PO-6013 | INV-52013 | Needs review | $80.00 (PO-6013 unit price) | Blank (INV-52013 unit price) | SET113: INV-52013 unit price is blank. Open the invoice and confirm the unit price against PO-6013 unit price $80.00. |
