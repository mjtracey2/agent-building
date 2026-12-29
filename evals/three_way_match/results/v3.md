# Haiku 5.5 Medium

| PO Number | Invoice Number | Exception Type | Expected Value | Actual Value | Evidence |
|---|---|---|---|---|---|
| PO-4001 | INV-187001 | Price | 40.00 (PO-4001 unit price) | 43.20 (INV-187001 unit price) | SET001: INV-187001 unit price vs PO-4001 unit price; variance +8.0%, over 2% tolerance |
| PO-4006 | INV-107006 | Quantity | Ordered 195 (PO-4006 quantity) | Received 205 (RR-7006 quantity received); Billed 205 (INV-107006 quantity) | SET006: RR-7006 quantity received vs PO-4006 quantity; INV-107006 quantity vs PO-4006 quantity |
| PO-4010 | INV-774010 | Missing receipt | Receiving report for PO-4010 | None in SET010 | SET010: no receiving_report.txt in set; PO-4010 and INV-774010 present |
| PO-4004 | INV-629004 | Duplicate invoice | First billed in SET004 (INV-629004) | Second copy in SET015 (INV-629004) | SET015: INV-629004 invoice number and vendor match SET004: INV-629004 |
| PO-4002 | INV-775002 | Duplicate invoice | First billed in SET002 (INV-775002) | Second copy in SET019 (INV-775002) | SET019: INV-775002 invoice number and vendor match SET002: INV-775002 |
| PO-4022 | INV-614022 | Missing receipt | Receiving report for PO-4022 | None in SET022 | SET022: no receiving_report.txt in set; PO-4022 and INV-614022 present |
| PO-4028 | INV-235028 | Price | 350.00 (PO-4028 unit price) | 334.25 (INV-235028 unit price) | SET028: INV-235028 unit price vs PO-4028 unit price; variance -4.5%, over 2% tolerance |
| PO-4029 | INV-261029 | Vendor mismatch | Copperfield Tooling Corporation (PO-4029 vendor) | Lakeshore Electrical Limited (RR-7029 vendor) | SET029: RR-7029 vendor vs PO-4029 vendor; INV-261029 vendor matches PO-4029 |
| PO-4031 | INV-860031 | Missing receipt | Receiving report for PO-4031 | None in SET031 | SET031: no receiving_report.txt in set; PO-4031 and INV-860031 present |
| PO-4032 | INV-834032 | Quantity | Ordered 105 (PO-4032 quantity); Received 105 (RR-7032 quantity received) | Billed 98 (INV-834032 quantity) | SET032: INV-834032 quantity vs PO-4032 quantity and RR-7032 quantity received |
| PO-4036 | INV-807036 | Quantity | Ordered 195 (PO-4036 quantity); Billed 195 (INV-807036 quantity) | Received 191 (RR-7036 quantity received) | SET036: RR-7036 quantity received vs PO-4036 quantity and INV-807036 quantity |
| PO-4038 | INV-466038 | Vendor mismatch | Maple Crest Industrial Corp. (PO-4038 vendor; RR-7038 vendor) | Riverbend Packaging Inc. (INV-466038 vendor) | SET038: INV-466038 vendor vs PO-4038 vendor and RR-7038 vendor |
