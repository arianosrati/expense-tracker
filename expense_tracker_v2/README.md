# Expense Tracker V2

[فارسی](README.fa.md) · [Project overview](../README.md)

Stage 2 of the expense tracker. The command-line interface, expense model, business logic, persistence and reports are separated into modules.

## Features

- Add, list, search, update and delete expenses.
- Filter by category and calculate totals.
- Record dates and generate category and monthly reports.
- Save changes to JSON and restore records at startup.
- Validate input, handle custom exceptions and log operation outcomes.

## Setup

Requires Python 3.10+. Uses only the Python standard library.

From this directory, optionally create a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Run the application:

```bash
python main.py
```

## Modules

| Module | Responsibility |
| --- | --- |
| `main.py` | CLI menu, input and output |
| `models.py` | Expense model and serialization |
| `services.py` | Expense operations |
| `storage.py` | JSON persistence using temporary-file replacement |
| `reports.py` | Extensible report interface and implementations |
| `validators.py` | Input validation |
| `decorators.py` | Operation logging |
| `exceptions.py` | Custom exceptions |
| `tests/` | Automated service, report and storage tests |

## Tests

From this directory:

```bash
python -m unittest discover -s tests -v
```

## Data and limitations

- Amounts are positive integers in a single currency unit.
- Dates use `YYYY-MM-DD`; a blank date when adding a record defaults to today.
- Data is stored in `data/expenses.json`, created as needed. A corrupt file prevents startup rather than being overwritten.
- Operation logs are written to `expense_tracker.log` when possible; otherwise logging falls back to the terminal.
- Local data and logs should not be committed.
- Concurrent access to the same data file is not supported. Deleted IDs may be reused after a restart.
