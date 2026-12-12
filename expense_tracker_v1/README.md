# Expense Tracker V1

[فارسی](README.fa.md) · [Project overview](../README.md)

Stage 1 of the expense tracker. This version uses a list of dictionaries to store records in memory and separate functions for each operation.

## Features

- Add, list and delete expenses by ID.
- Search titles and filter categories without case sensitivity.
- Calculate total expenses.
- Validate positive whole-number amounts and non-empty text.

## Run

From this directory:

```bash
python main.py
```

All code is contained in `main.py`. No third-party dependencies are required.

## Limitations

Records are lost when the application exits. Amounts must be positive integers in a single currency unit. Persistent storage and editing are available in [V2](../expense_tracker_v2/).
