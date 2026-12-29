Inputs:
    PO - Quantity, Unit Price, Vendor, PO Number
    Receiving Report - Quantity, Vendor, Report Number
    Invoice - Quantity, Unit Price, Vendor, Invoice Number

Steps:
1. Check that all three documents exist.
2. Compare the quantity billed versus the quantity received for any difference.
3. Compare the unit price between the invoice and PO for any difference.
4. Compare Vendor and Invoice Number across all documents
5. Record all exceptions for each transaction

Tolerances:
- greater than 2% difference in unit price between invoice and PO is an exception.
- no tolerance for quantity difference.

Exceptions:
1. Price: variance over 2%, either positive or negative
2. Quantity: any mismatch
3. Missing receipt: invoiced with no receiving report
4. Duplicate invoice: the same invoice billed twice
5. Vendor mismatch: the invoice vendor isn't the PO vendor

Output:
PO Number | Invoice Number | Exception Type | Expected Value | Actual Value