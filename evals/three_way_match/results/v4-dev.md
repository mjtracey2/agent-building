# Haiku 5.5 Medium

| PO Number | Invoice Number | Exception Type | Expected Value | Actual Value | Evidence |
|---|---|---|---|---|---|
| PO-4001 | INV-187001 | Price | $40.00 (PO-4001 unit price) | $43.20 (INV-187001 unit price, +8.0%) | SET001: INV-187001 unit price vs PO-4001 unit price |
| PO-4006 | INV-107006 | Quantity | Ordered 195 (PO-4006 quantity); billed and received should equal 195 | Received 205 (RR-7006 quantity received); billed 205 (INV-107006 quantity) | SET006: RR-7006 quantity received vs PO-4006 quantity; INV-107006 quantity vs PO-4006 quantity |
| PO-4010 | INV-774010 | Missing receipt | Receiving report for PO-4010 | None in set | SET010: no receiving report in set for PO-4010 |
| PO-4004 | INV-629004 | Duplicate invoice | INV-629004 first appears in SET004 (vendor Lakeshore Electrical Limited) | INV-629004 appears again in SET015 (vendor Lakeshore Electrical Limited) | SET015: INV-629004 invoice number vs SET004: INV-629004 invoice number (same vendor) |
| PO-4002 | INV-775002 | Duplicate invoice | INV-775002 first appears in SET002 (vendor Ironwood Fasteners Inc.) | INV-775002 appears again in SET019 (vendor Ironwood Fasteners Inc.) | SET019: INV-775002 invoice number vs SET002: INV-775002 invoice number (same vendor) |
| PO-4022 | INV-614022 | Missing receipt | Receiving report for PO-4022 | None in set | SET022: no receiving report in set for PO-4022 |
| PO-4028 | INV-235028 | Price | $350.00 (PO-4028 unit price) | $334.25 (INV-235028 unit price, -4.5%) | SET028: INV-235028 unit price vs PO-4028 unit price |
| PO-4029 | INV-261029 | Vendor mismatch | Copperfield Tooling Corporation (PO-4029 vendor) | Lakeshore Electrical Limited (RR-7029 vendor) | SET029: RR-7029 vendor vs PO-4029 vendor |
| PO-4031 | INV-860031 | Missing receipt | Receiving report for PO-4031 | None in set | SET031: no receiving report in set for PO-4031 |
| PO-4032 | INV-834032 | Quantity | Ordered 105 (PO-4032 quantity); billed and received should equal 105 | Received 105 (RR-7032 quantity received); billed 98 (INV-834032 quantity) | SET032: INV-834032 quantity vs PO-4032 quantity; RR-7032 quantity received vs PO-4032 quantity |
| PO-4036 | INV-807036 | Quantity | Ordered 195 (PO-4036 quantity); billed and received should equal 195 | Received 191 (RR-7036 quantity received); billed 195 (INV-807036 quantity) | SET036: RR-7036 quantity received vs PO-4036 quantity; INV-807036 quantity vs PO-4036 quantity |
| PO-4038 | INV-466038 | Vendor mismatch | Maple Crest Industrial Corp. (PO-4038 vendor) | Riverbend Packaging Inc. (INV-466038 vendor) | SET038: INV-466038 vendor vs PO-4038 vendor |
