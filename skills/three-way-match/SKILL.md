---
name: three-way-match
description: Performs a three-way match test between a Purchase Order, Receiving Report, and Invoice. Use when asked to match or test purchase orders, receiving reports and invoices.
---

# Purpose
The three-way match test verifies consistency in unit price, quantity, and vendor across Purchase Orders, Receiving Reports, and Invoices.

# Inputs:
    PO - Quantity, Unit Price, Vendor, PO Number
    Receiving Report - Quantity, Vendor, Report Number, PO Number
    Invoice - Quantity, Unit Price, Vendor, Invoice Number, PO Number

# Steps:
1. Check that all three documents exist. Record the missing document and skip the steps tied to the missing document.
2. Compare the quantity billed with the quantity received and the quantity ordered for any difference.
3. Compare the unit price between the invoice and PO for any difference.
4. Compare the vendor name on the PO, receiving report and invoice within one set.
5. Compare each invoice's vendor and invoice number with every other invoice in the full batch.
6. Record all exceptions for each transaction

# Tolerances & Rules:
- greater than 2% difference in unit price between invoice and PO is an exception.
- no tolerance for quantity difference.

# Exception Types:
1. Price: variance over 2%, either positive or negative
2. Quantity: any mismatch, either positive or negative
3. Missing receipt: invoiced with no receiving report
4. Duplicate invoice: the same vendor AND the same invoice number (ignore dashes and leading zeros in the number). The same number from a different vendor is not a duplicate. Only the second copy is the exception.
5. Vendor mismatch: the vendor isn't the same on all three documents (mismatches like "Limited" vs. "Ltd." or "Corporation" vs. "Corp." should not be flagged)
6. Needs review: a field you need to compare is blank, or a vendor name looks like a misspelling (a letter or two off, not a different word). Never guess, and do not record Price, Quantity or Vendor mismatch for that field. Say what a person must check. Still record any other comparison that fails.

# Output format:
PO Number | Invoice Number | Exception Type | Expected Value | Actual Value | Evidence

One row per set per exception type. For a quantity exception, show ordered, received and billed quantities in that row.
Cite the set number, document number and field for both values, e.g. SET012: INV-1042 unit price vs PO-0311 unit price.

# Do Not:
- Do not guess any missing values.
- If the receiving report is missing, record only 'Missing receipt' for it. Do not also record a quantity or vendor mismatch because of the missing report.

# Human Review:
- Open the cited documents for every flag and confirm the values.
- Decide on anything the agent couldn't determine, such as a missing field or an unclear vendor name.
- Record the conclusion, their name and the date.