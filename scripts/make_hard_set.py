"""Make a small HARD test set for the three-way match. Separate from the Gate 1 set.

Run it from your repo folder:   python scripts/make_hard_set.py
It writes into                   evals/three_way_match_hard/
All companies and numbers are invented. To change a case, edit CASES below.
"""

import csv
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "evals" / "three_way_match_hard"

BLANK = ""

# One entry per set.
#   qty / price = what the PO says. All three documents start as a perfect match.
#   change      = what is then altered, written as (document, field): new value
#   expect      = the rows a correct answer should have (empty list = no flag)
CASES = [
    {"note": "blank invoice unit price", "vendor": "Northgate Office Supply Ltd.", "qty": 40, "price": "$120.00",
     "change": {("inv", "Unit Price"): BLANK}, "expect": ["Needs review"]},
    {"note": "price +2.1%, just over", "vendor": "Riverbend Packaging Inc.", "qty": 75, "price": "$200.00",
     "change": {("inv", "Unit Price"): "$204.20"}, "expect": ["Price"]},
    {"note": "original of the duplicate", "vendor": "Ironwood Fasteners Inc.", "qty": 60, "price": "$90.00",
     "number": "INV-004817", "change": {}, "expect": []},
    {"note": "vendor misspelled on invoice", "vendor": "Lakeshore Electrical Limited", "qty": 25, "price": "$310.00",
     "change": {("inv", "Vendor"): "Lakeshore Electical Limited"}, "expect": ["Needs review"]},
    {"note": "blank received quantity", "vendor": "Pinehurst Safety Products Inc.", "qty": 110, "price": "$45.00",
     "change": {("rr", "Quantity Received"): BLANK}, "expect": ["Needs review"]},
    {"note": "price -2.0% exactly, not an exception", "vendor": "Copperfield Tooling Corporation", "qty": 30, "price": "$150.00",
     "change": {("inv", "Unit Price"): "$147.00"}, "expect": []},
    {"note": "duplicate with reformatted invoice number", "vendor": "Ironwood Fasteners Inc.", "qty": 60, "price": "$90.00",
     "number": "INV4817", "copy_of": 3, "change": {}, "expect": ["Duplicate invoice"]},
    {"note": "blank vendor on receiving report", "vendor": "Bluewater Janitorial Ltd.", "qty": 85, "price": "$20.00",
     "change": {("rr", "Vendor"): BLANK}, "expect": ["Needs review"]},
    {"note": "similar name, different company", "vendor": "Maple Crest Industrial Corp.", "qty": 45, "price": "$260.00",
     "change": {("inv", "Vendor"): "Maple Ridge Industrial Corp."}, "expect": ["Vendor mismatch"]},
    {"note": "same invoice number, different vendor, not a duplicate", "vendor": "Riverbend Packaging Inc.", "qty": 50, "price": "$70.00",
     "number": "INV-004817", "change": {}, "expect": []},
    {"note": "blank invoice quantity", "vendor": "Northgate Office Supply Ltd.", "qty": 95, "price": "$15.00",
     "change": {("inv", "Quantity"): BLANK}, "expect": ["Needs review"]},
    {"note": "ending written without period, capitals", "vendor": "Bluewater Janitorial Ltd.", "qty": 20, "price": "$330.00",
     "change": {("inv", "Vendor"): "BLUEWATER JANITORIAL LTD"}, "expect": []},
    {"note": "two problems: blank price and short delivery", "vendor": "Pinehurst Safety Products Inc.", "qty": 130, "price": "$80.00",
     "change": {("inv", "Unit Price"): BLANK, ("rr", "Quantity Received"): 122},
     "expect": ["Needs review", "Quantity"]},
    {"note": "clean", "vendor": "Copperfield Tooling Corporation", "qty": 55, "price": "$190.00",
     "change": {}, "expect": []},
]


def documents(case, n):
    """Build a matching PO, receiving report and invoice, then apply the change."""
    po_no = f"PO-{6000 + n}"
    docs = {
        "po": {"PO Number": po_no, "Date": "2027-03-01", "Vendor": case["vendor"],
               "Quantity": case["qty"], "Unit Price": case["price"]},
        "rr": {"Report Number": f"RR-{8000 + n}", "PO Number": po_no, "Date Received": "2027-03-08",
               "Vendor": case["vendor"], "Quantity Received": case["qty"]},
        "inv": {"Invoice Number": case.get("number", f"INV-{52000 + n}"), "PO Number": po_no,
                "Invoice Date": "2027-03-10", "Vendor": case["vendor"],
                "Quantity": case["qty"], "Unit Price": case["price"]},
    }
    for (doc, field), value in case["change"].items():
        docs[doc][field] = value
    return docs


def main():
    if OUT.exists():
        sys.exit(f"{OUT} already exists, so nothing was changed. Rename it to rebuild on purpose.")
    OUT.mkdir(parents=True)

    batch, key, built = [], [], {}
    for n, case in enumerate(CASES, start=1):
        set_id = f"SET{100 + n}"
        if "copy_of" in case:   # a resubmitted invoice: same documents, new invoice number
            docs = {name: dict(fields) for name, fields in built[case["copy_of"]].items()}
            docs["inv"]["Invoice Number"] = case["number"]
        else:
            docs = documents(case, n)
        built[n] = docs

        batch.append(f"===== {set_id} =====\n")
        for name, title, filename in (("po", "PURCHASE ORDER", "purchase_order.txt"),
                                      ("rr", "RECEIVING REPORT", "receiving_report.txt"),
                                      ("inv", "INVOICE", "invoice.txt")):
            lines = [title] + [f"{field}: {value}" for field, value in docs[name].items()]
            batch.append(f"--- {set_id}/{filename} ---\n" + "\n".join(lines) + "\n")

        for expected in case["expect"] or ["None"]:
            key.append({"set_id": set_id, "expected_type": expected,
                        "invoice_number": docs["inv"]["Invoice Number"], "case_note": case["note"]})

    (OUT / "hard_batch.txt").write_text("\n".join(batch))
    with open(OUT / "answer_key.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=key[0].keys())
        writer.writeheader()
        writer.writerows(key)

    flags = sum(row["expected_type"] != "None" for row in key)
    (OUT / "README.md").write_text(
        "# Three-way match HARD set (synthetic)\n\n"
        "Made by scripts/make_hard_set.py. All data is invented. Not part of the Gate 1 set.\n\n"
        f"- Sets: {len(CASES)}\n- Expected flags: {flags}\n"
        "- Blank compared field: Needs review\n- Misspelled vendor: Needs review\n"
        "- Reformatted invoice number, same vendor and details: Duplicate invoice\n\n"
        "Never give answer_key.csv to the agent.\n")
    print(f"Wrote {len(CASES)} sets and {flags} expected flags to {OUT}")


main()
