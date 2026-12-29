# Three-way match test set (synthetic)

Made by scripts/make_test_set.py with SEED=42. All data is invented.

- Sets: 50 (40 dev, 10 holdout)
- Exception sets: 15, one exception each
  - Price: 3
  - Quantity: 3
  - Missing receipt: 3
  - Duplicate invoice: 3
  - Vendor mismatch: 3
- Near misses (not exceptions): price 1.9% and 2.0%, Ltd./Limited, Corp./Corporation
- Messy sets: typos and blank fields that the procedure does not compare
- Duplicate pairs: only the second (higher set number) is the exception
- Missing receipt: counted once, not also as a quantity mismatch
- Not covered yet: scanned documents, blank quantity, price or vendor

Never give answer_key.csv to the agent. Use holdout only for the gate score.
