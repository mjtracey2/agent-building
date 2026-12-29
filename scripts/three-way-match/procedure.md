Inputs:
    PO - Quantity, Unit Price, Vendor, PO Number
    Receiving Report - Quantity, Vendor, Report Number, PO Number
    Invoice - Quantity, Unit Price, Vendor, Invoice Number, PO Number

Steps:
1. Check that all three documents exist. Record the missing document and skips the steps tied to the missing document.
2. Compare the quantity billed with the quantity received and the quantity ordered for any difference.
3. Compare the unit price between the invoice and PO for any difference.
4. Compare the vendor name on the PO, receiving report and invoice within one set.
5. Compare each invoice's vendor and invoice number with every other invoice in the full batch.
6. Record all exceptions for each transaction

Tolerances:
- greater than 2% difference in unit price between invoice and PO is an exception.
- no tolerance for quantity difference.

Exceptions:
1. Price: variance over 2%, either positive or negative
2. Quantity: any mismatch, either positive or negative
3. Missing receipt: invoiced with no receiving report
4. Duplicate invoice: the same invoice billed twice
5. Vendor mismatch: the vendor isn't the same on all three documents (mismatches like "Limited" vs. "Ltd." or "Corporation" vs. "Corp." should not be flagged)

Output:
PO Number | Invoice Number | Exception Type | Expected Value | Actual Value | Evidence