Inputs:
    PO - Quantity, Total Price, Vendor
    Receiving Report - Quantity, Vendor
    Invoice - Quantity, Total Price, Vendor

Steps:
1. Check that all three documents exist.
2. Check the quantity billed versus the quantity received. Any difference is an exception.
3. Check the difference in total price between the invoice and PO. A difference OVER 2% is an exception.
4. Check that the vendor matches across all documents.

Tolerances:
- greater than 2% difference between invoice and PO is an exception.
- no tolerance for quantity difference.

Exceptions:
1. Price: variance over 2%
2. Quantity: any mismatch
3. Missing receipt: invoiced with no receiving report
4. Duplicate invoice: the same invoice billed twice
5. Vendor mismatch: the invoice vendor isn't the PO vendor

Output:
Document Type | Quantity | Total Value | Vendor | Document Type | Quantity | Vendor | Document Type | Quantity | Total Value | Vendor | Price Variance | Acceptable? | Quantity Matches? | Vendor Matches?