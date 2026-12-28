
# Automated Validation Script for Insurance Leads

## Project Overview
This project is developed using Python to automatically validate insurance lead data and identify incorrect or missing information.

## Features
- Reads insurance leads from a CSV dataset.
- Checks customer age (18-99).
- Validates email information.
- Detects missing fields.
- Separates valid and invalid leads.
- Generates an invalid leads report automatically.

## Technologies Used
- Python 3
- CSV Module
- VS Code

## Project Structure

Insurance_Leads_Validation/
├── datasets/
│   ├── leads.csv
│   └── invalid_leads.csv
├── validate_leads.py
└── README.md

## How to Run

1. Open the project in VS Code.
2. Open the terminal.
3. Run:

```bash
py validate_leads.py
```

## Validation Rules
1. Age must be between 18 and 99.
2. Email must contain @.
3. Required fields must not be empty.

## Output
The program displays valid and invalid lead counts and generates an invalid_leads.csv report.

## Author
Komal Singh
