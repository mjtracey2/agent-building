# Haiku 5.5 Medium

| PO Number | Invoice Number | Exception Type | Expected Value | Actual Value | Evidence |
|---|---|---|---|---|---|
| PO-6001 | INV-52001 | Price (value missing) | PO-6001 unit price: $120.00 | INV-52001 unit price: blank | SET101: INV-52001 unit price vs PO-6001 unit price |
| PO-6002 | INV-52002 | Price (+2.10%) | PO-6002 unit price: $200.00 | INV-52002 unit price: $204.20 | SET102: INV-52002 unit price vs PO-6002 unit price |
| PO-6004 | INV-52004 | Vendor mismatch | PO-6004 vendor: Lakeshore Electrical Limited | INV-52004 vendor: Lakeshore Electical Limited | SET104: INV-52004 vendor vs PO-6004 vendor and RR-8004 vendor |
| PO-6005 | INV-52005 | Quantity (value missing) | RR-8005 quantity received = 110 (PO-6005 ordered 110; INV-52005 billed 110) | RR-8005 quantity received: blank | SET105: RR-8005 quantity received vs PO-6005 quantity ordered and INV-52005 quantity billed |
| PO-6003 | INV4817 | Duplicate invoice | INV-004817 (SET103, Ironwood Fasteners Inc.) | INV4817 (SET107, Ironwood Fasteners Inc.) | SET107: INV4817 invoice number vs SET103: INV-004817 invoice number, same vendor |
| PO-6008 | INV-52008 | Vendor mismatch (value missing) | PO-6008 vendor: Bluewater Janitorial Ltd. | RR-8008 vendor: blank | SET108: RR-8008 vendor vs PO-6008 vendor and INV-52008 vendor |
| PO-6009 | INV-52009 | Vendor mismatch | PO-6009 vendor: Maple Crest Industrial Corp. | INV-52009 vendor: Maple Ridge Industrial Corp. | SET109: INV-52009 vendor vs PO-6009 vendor and RR-8009 vendor |
| PO-6011 | INV-52011 | Quantity (value missing) | PO-6011 ordered 95; RR-8011 received 95; INV-52011 billed 95 | INV-52011 quantity billed: blank | SET111: INV-52011 quantity billed vs PO-6011 quantity ordered and RR-8011 quantity received |
| PO-6013 | INV-52013 | Quantity | Billed 122 (= received); PO-6013 ordered 130 | Billed 130; RR-8013 received 122; PO-6013 ordered 130 | SET113: INV-52013 quantity billed vs RR-8013 quantity received; PO-6013 quantity ordered |
| PO-6013 | INV-52013 | Price (value missing) | PO-6013 unit price: $80.00 | INV-52013 unit price: blank | SET113: INV-52013 unit price vs PO-6013 unit price |
