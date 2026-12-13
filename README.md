# Expense Tracker

[![Python CI](https://github.com/arianosrati/expense-tracker/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/arianosrati/expense-tracker/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Tests](https://img.shields.io/badge/Unit%20Tests-23-blue)

[فارسی](README.fa.md)

A command-line application for managing personal expenses in Python. The project is organized into two independently runnable versions, progressing from function-based programming to a modular, object-oriented design.

## Versions

| Stage | Version | Features |
| --- | --- | --- |
| 1 | [V1](expense_tracker_v1/) | Add, list, search, delete, filter and total expenses using lists, dictionaries and functions. |
| 2 | [V2](expense_tracker_v2/) | Adds editing, dates, JSON persistence, category and monthly reports, error handling and automated tests. |

## Screenshots

### Expense Tracker V1

![Expense Tracker V1 overview](assets/screenshots/v1-overview.png)

### Expense Tracker V2

![Expense Tracker V2 overview](assets/screenshots/v2-overview.png)

<details>
<summary>Category report, monthly report and automated tests</summary>

### Category report

![Category report](assets/screenshots/v2-category-report.png)

### Monthly report

![Monthly report](assets/screenshots/v2-monthly-report.png)

### Automated tests

![Automated tests](assets/screenshots/automated-tests.png)

</details>

## Getting started

Python 3.10+ is recommended for both versions and required for V2. No third-party dependencies are needed.

From the repository root, run either version:

```bash
python expense_tracker_v1/main.py
```

```bash
python expense_tracker_v2/main.py
```

## Tests

From the repository root:

```bash
cd expense_tracker_v2
python -m unittest discover -s tests -v
```

## Data and limitations

V1 stores data in memory only. V2 stores data locally in `expense_tracker_v2/data/expenses.json` and creates the file when needed. Amounts are positive integers in a single currency unit. V2 is designed for single-user, single-process use.

See the README in each version for implementation details and usage.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.