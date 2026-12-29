"""Make a synthetic test set for the three-way match procedure.

Run it from your repo folder:   python scripts/make_test_set.py
It writes everything into        evals/three_way_match/
All companies and numbers are invented.
"""

import csv
import random
import sys
from datetime import date, timedelta
from pathlib import Path

# ---- Settings you can change -------------------------------------------------
SEED = 42            # same seed = exactly the same test set every time
TOTAL_SETS = 50      # number of document sets (Phase 2: 200)
PER_TYPE = 3         # exceptions of each of the 5 types (Phase 2: 10)
HOLDOUT_SHARE = 0.2  # share of sets saved for the final gate score

OUT = Path(__file__).resolve().parent.parent / "evals" / "three_way_match"

TYPES = ["Price", "Quantity", "Missing receipt", "Duplicate invoice", "Vendor mismatch"]

# (name without the ending, ending)
VENDORS = [
    ("Northgate Office Supply", "Ltd."), ("Riverbend Packaging", "Inc."),
    ("Maple Crest Industrial", "Corp."), ("Lakeshore Electrical", "Limited"),
    ("Pinehurst Safety Products", "Inc."), ("Copperfield Tooling", "Corporation"),
    ("Bluewater Janitorial", "Ltd."), ("Ironwood Fasteners", "Inc."),
]
LONG_SHORT = {"Ltd.": "Limited", "Limited": "Ltd.", "Corp.": "Corporation", "Corporation": "Corp."}
ITEMS = ["Copy paper, case", "Shipping cartons, bundle", "Work gloves, box", "LED panel light",
         "Hex bolts, pail", "Floor cleaner, drum", "Toner cartridge", "Safety glasses, box"]


def money(cents):
    return f"${cents / 100:,.2f}"


# ---- Step 1: decide what each set is testing ---------------------------------
def plan_sets():
    """Return two lists of 'recipes': one for dev, one for holdout."""
    exceptions = [(kind, i) for i in range(PER_TYPE) for kind in TYPES]
    hold_count = round(TOTAL_SETS * HOLDOUT_SHARE)
    hold_exceptions = round(len(exceptions) * HOLDOUT_SHARE)

    # Spread the holdout exceptions across different types (Price, Duplicate, Vendor, ...)
    wanted = [TYPES[i] for i in (0, 3, 4, 1, 2)]
    holdout_ex = []
    for n in range(hold_exceptions):
        kind = wanted[n % len(wanted)]
        pick = next(e for e in exceptions if e[0] == kind)
        exceptions.remove(pick)
        holdout_ex.append(pick)

    scale = max(1, TOTAL_SETS // 50)
    near = ["price+1.9", "price-1.9", "price+2.0", "price-2.0", "suffix Ltd", "suffix Corp"] * scale
    messy = ["typo", "typo", "blank field", "blank field"] * scale

    def build(ex_list, size, near_list, messy_list):
        recipes = [{"kind": k, "variant": v % 3} for k, v in ex_list]
        # every duplicate needs an earlier, clean "original" in the same split
        for n, r in enumerate([r for r in recipes if r["kind"] == "Duplicate invoice"]):
            r["pair"] = n
            recipes.append({"kind": "None", "note": "original of a duplicate", "pair": n})
        recipes += [{"kind": "None", "note": x} for x in near_list + messy_list]
        if len(recipes) > size:
            sys.exit("Too many special cases for TOTAL_SETS. Raise TOTAL_SETS or lower PER_TYPE.")
        recipes += [{"kind": "None", "note": "clean"} for _ in range(size - len(recipes))]
        return recipes

    hold_near = near[:scale]
    holdout = build(holdout_ex, hold_count, hold_near, messy[:scale])
    dev = build(exceptions, TOTAL_SETS - hold_count, near[scale:], messy[scale:])
    return dev, holdout


def shuffle(recipes):
    """Mix the order: no 3 exceptions in a row."""
    while True:
        random.shuffle(recipes)
        flags = [r["kind"] != "None" for r in recipes]
        if not any(all(flags[i:i + 3]) for i in range(len(flags) - 2)):
            break
    # make sure each original comes before its duplicate
    for i, r in enumerate(recipes):
        if r["kind"] == "Duplicate invoice":
            j = next(j for j, o in enumerate(recipes)
                     if o.get("pair") == r["pair"] and o["kind"] == "None")
            if j > i:
                recipes[i], recipes[j] = recipes[j], recipes[i]
    return recipes


# ---- Step 2: build the three documents for one set ---------------------------
def make_documents(recipe, number):
    """Start with a perfect match, then plant the one thing this set tests."""
    name, ending = random.choice(VENDORS)
    note = recipe.get("note", "")
    if note == "suffix Ltd":
        name, ending = random.choice([v for v in VENDORS if v[1] in ("Ltd.", "Limited")])
    if note == "suffix Corp":
        name, ending = random.choice([v for v in VENDORS if v[1] in ("Corp.", "Corporation")])
    vendor = f"{name} {ending}"

    qty = random.randrange(20, 201, 5)
    price = random.randrange(1, 40) * 1000  # in cents, multiples of $10 so % come out exact
    po_date = date(2027, 1, 4) + timedelta(days=random.randrange(0, 40))

    po = {"PO Number": f"PO-{4000 + number}", "Date": po_date.isoformat(), "Vendor": vendor,
          "Item": random.choice(ITEMS), "Quantity": qty, "Unit Price": price,
          "Payment Terms": "Net 30"}
    rr = {"Report Number": f"RR-{7000 + number}", "PO Number": po["PO Number"],
          "Date Received": (po_date + timedelta(days=7)).isoformat(), "Vendor": vendor,
          "Item": po["Item"], "Quantity Received": qty, "Received By": "Warehouse"}
    inv = {"Invoice Number": f"INV-{random.randrange(100, 999)}{number:03d}",
           "PO Number": po["PO Number"],
           "Invoice Date": (po_date + timedelta(days=9)).isoformat(), "Vendor": vendor,
           "Item": po["Item"], "Quantity": qty, "Unit Price": price}

    kind, variant = recipe["kind"], recipe.get("variant", 0)
    expected = actual = evidence = ""

    if note.startswith("price"):
        pct10 = {"price+1.9": 19, "price-1.9": -19, "price+2.0": 20, "price-2.0": -20}[note]
        inv["Unit Price"] = price + price * pct10 // 1000
    elif note.startswith("suffix"):
        inv["Vendor"] = f"{name} {LONG_SHORT[ending]}"

    if kind == "Price":
        pct10 = [21, -45, 80][variant]  # +2.1%, -4.5%, +8.0%
        inv["Unit Price"] = price + price * pct10 // 1000
        expected, actual = money(price), money(inv["Unit Price"])
        evidence = "purchase_order: Unit Price; invoice: Unit Price"
    elif kind == "Quantity":
        if variant == 0:    # short delivery, billed in full
            rr["Quantity Received"] = qty - random.randrange(2, 10)
        elif variant == 1:  # billed less than received
            inv["Quantity"] = qty - random.randrange(2, 10)
        else:               # over-delivered and billed: only the PO shows it
            inv["Quantity"] = rr["Quantity Received"] = qty + 10
        expected = f"ordered {qty}, received {rr['Quantity Received']}"
        actual = f"billed {inv['Quantity']}"
        evidence = "purchase_order: Quantity; receiving_report: Quantity Received; invoice: Quantity"
    elif kind == "Missing receipt":
        rr = None
        expected, actual = "receiving report on file", "none"
        evidence = "invoice; no receiving_report in this set"
    elif kind == "Vendor mismatch":
        other = random.choice([f"{n} {e}" for n, e in VENDORS if n != name])
        if variant == 2:    # only the receiving report differs
            rr["Vendor"] = other
            evidence = "purchase_order: Vendor; receiving_report: Vendor"
        else:
            inv["Vendor"] = other
            evidence = "purchase_order: Vendor; invoice: Vendor"
        expected, actual = vendor, other

    # Messy documents. These change nothing the procedure compares.
    typo = note == "typo" or (kind == "Price" and variant == 0)
    if note == "blank field":
        rr["Received By"] = ""
        po["Payment Terms"] = ""

    key = {"exception_type": kind, "po_number": po["PO Number"],
           "invoice_number": inv["Invoice Number"], "expected_value": expected,
           "actual_value": actual, "evidence": evidence,
           "case_note": note or f"{kind} variant {variant + 1}"}
    return {"po": po, "rr": rr, "inv": inv, "typo": typo}, key


def to_text(title, fields, typo):
    lines = [title]
    for label, value in fields.items():
        if label == "Unit Price":
            value = money(value)
        if typo and label == "Item":
            label = "Iten"
        lines.append(f"{label}: {value}")
    if typo:
        lines.append("Note: plese process at your earlist convienence")
    return "\n".join(lines) + "\n"


# ---- Step 3: write the files and the answer key ------------------------------
def main():
    if OUT.exists():
        sys.exit(f"{OUT} already exists. The answer key is frozen, so nothing was changed.\n"
                 "To rebuild on purpose, delete or rename that folder first.")
    random.seed(SEED)
    dev, holdout = plan_sets()
    answer_key = []
    number = 0

    for split, recipes in (("dev", shuffle(dev)), ("holdout", shuffle(holdout))):
        batch = []
        originals = {}
        for recipe in recipes:
            number += 1
            set_id = f"SET{number:03d}"

            if recipe["kind"] == "Duplicate invoice":
                first_id, docs, first_key = originals[recipe["pair"]]
                key = dict(first_key, exception_type="Duplicate invoice",
                           expected_value="billed once",
                           actual_value=f"also billed in {first_id}",
                           evidence=f"invoice in {set_id}; invoice in {first_id}",
                           case_note="resubmitted copy; flag this one, not the first")
            else:
                docs, key = make_documents(recipe, number)
                if "pair" in recipe:
                    originals[recipe["pair"]] = (set_id, docs, key)

            files = {"purchase_order.txt": to_text("PURCHASE ORDER", docs["po"], docs["typo"])}
            if docs["rr"]:
                files["receiving_report.txt"] = to_text("RECEIVING REPORT", docs["rr"], docs["typo"])
            files["invoice.txt"] = to_text("INVOICE", docs["inv"], docs["typo"])

            folder = OUT / split / set_id
            folder.mkdir(parents=True)
            batch.append(f"===== {set_id} =====\n")
            for filename, text in files.items():
                (folder / filename).write_text(text)
                batch.append(f"--- {set_id}/{filename} ---\n{text}")

            answer_key.append({"set_id": set_id, "split": split,
                               "is_exception": "no" if key["exception_type"] == "None" else "yes",
                               **key})

        (OUT / f"{split}_batch.txt").write_text("\n".join(batch))

    with open(OUT / "answer_key.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=answer_key[0].keys())
        writer.writeheader()
        writer.writerows(answer_key)

    counts = {t: sum(r["exception_type"] == t for r in answer_key) for t in TYPES}
    n_ex = sum(counts.values())
    (OUT / "README.md").write_text(
        "# Three-way match test set (synthetic)\n\n"
        f"Made by scripts/make_test_set.py with SEED={SEED}. All data is invented.\n\n"
        f"- Sets: {TOTAL_SETS} ({len(dev)} dev, {len(holdout)} holdout)\n"
        f"- Exception sets: {n_ex}, one exception each\n"
        + "".join(f"  - {t}: {c}\n" for t, c in counts.items()) +
        "- Near misses (not exceptions): price 1.9% and 2.0%, Ltd./Limited, Corp./Corporation\n"
        "- Messy sets: typos and blank fields that the procedure does not compare\n"
        "- Duplicate pairs: only the second (higher set number) is the exception\n"
        "- Missing receipt: counted once, not also as a quantity mismatch\n"
        "- Not covered yet: scanned documents, blank quantity, price or vendor\n\n"
        "Never give answer_key.csv to the agent. Use holdout only for the gate score.\n")

    print(f"Wrote {TOTAL_SETS} sets to {OUT}")
    print(f"Exceptions: {n_ex}  {counts}")


main()
