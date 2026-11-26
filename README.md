# Automated Data Validation Tool

A Python-based application that automatically validates CSV and Excel files against user-defined JSON validation rules. It identifies invalid records, detects duplicate values, and generates separate reports for valid and invalid data.

## 1. Project Overview

The Automated Data Validation Tool is designed to simplify data quality checking by applying configurable validation rules to structured datasets.

Users can provide a CSV or Excel file and a JSON configuration file. The application validates each record, collects validation errors, separates valid and invalid records, and generates reports.

The application uses an interactive command-line interface (CLI), so users do not need to provide command-line arguments.

## 2. Features

- **CSV and Excel Support:** Read CSV, XLSX, XLSM, and XLS input files.
- **JSON-Based Configuration:** Define validation rules externally without modifying Python code.
- **Required Field Validation:** Check whether mandatory fields contain values.
- **Email Validation:** Identify invalid email formats.
- **Phone Validation:** Validate phone numbers using regular expressions.
- **Integer Validation:** Ensure values contain valid integers.
- **Numeric Range Validation:** Check minimum and maximum values.
- **Allowed Values Validation:** Restrict columns to predefined values.
- **Duplicate Detection:** Identify duplicate values in columns configured with `unique: true`.
- **Multiple Error Detection:** Collect multiple validation errors for a single record.
- **Separate Reports:** Generate separate CSV files for valid and invalid records.
- **Excel Reports:** Generate an Excel workbook containing separate worksheets for valid and invalid records.
- **Validation Summary:** Display record counts, validation failures, percentages, and schema information.
- **Logging:** Maintain application logs for debugging and monitoring.
- **Exception Handling:** Handle file processing and configuration errors.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing and manipulation |
| OpenPyXL | Excel file reading and writing |
| Regular Expressions | Email, phone, and pattern validation |
| JSON | External validation configuration |
| Pytest | Automated testing |
| Logging | Application logging |

## 4. Project Structure

```text
automated-data-validation/
│
├── config/
│   └── employee_rules.json
│
├── data/
│   ├── input/
│   │   ├── employees.csv
│   │   └── employees.xlsx
│   │
│   └── output/
│
├── logs/
│   └── application.log
│
├── src/
│   ├── __init__.py
│   ├── exceptions.py
│   ├── logger.py
│   ├── file_reader.py
│   ├── config_loader.py
│   ├── validators.py
│   ├── duplicate_validator.py
│   ├── validation_engine.py
│   ├── report_generator.py
│   └── summary_generator.py
│
├── tests/
│   ├── __init__.py
│   ├── test_file_reader.py
│   ├── test_config_loader.py
│   ├── test_validators.py
│   ├── test_duplicate_validator.py
│   ├── test_validation_engine.py
│   ├── test_report_generator.py
│   └── test_summary_generator.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 5. Installation and Setup

### Prerequisites

- Python 3.10 or later
- pip
- Git (optional)

### Step 1: Clone the repository

```bash
git clone https://github.com/Alinps/automated-data-validation
```

Navigate into the project directory:

```bash
cd automated-data-validation
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate the environment.

**Linux / macOS:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Prepare input files

Place your CSV or Excel files inside:

```text
data/input/
```

Place your JSON validation configuration inside:

```text
config/
```

## 6. Validation Configuration

The application uses an external JSON file to define validation rules.

Example: `config/employee_rules.json`

```json
{
    "Name": {
        "required": true
    },
    "Email": {
        "required": true,
        "type": "email",
        "unique": true
    },
    "Phone": {
        "required": true,
        "type": "phone",
        "unique": true
    },
    "Age": {
        "required": true,
        "type": "integer",
        "min": 18,
        "max": 60
    },
    "Department": {
        "required": true,
        "allowed_values": [
            "HR",
            "IT",
            "Finance",
            "Sales"
        ]
    }
}
```

### Supported validation rules

| Rule | Description | Example |
|---|---|---|
| `required` | Checks whether a field is empty | `"required": true` |
| `type: email` | Validates email format | `"type": "email"` |
| `type: phone` | Validates phone format | `"type": "phone"` |
| `type: integer` | Checks integer values | `"type": "integer"` |
| `type: numeric` | Checks numeric values | `"type": "numeric"` |
| `min` | Defines minimum numeric value | `"min": 18` |
| `max` | Defines maximum numeric value | `"max": 60` |
| `allowed_values` | Restricts accepted values | `"allowed_values": ["HR", "IT"]` |
| `unique` | Detects duplicate values | `"unique": true` |
| `pattern` | Defines a custom regular expression for phone validation | `"pattern": "^\\\\+?[0-9]{10,15}$"` |

**Note:** The `pattern` rule is intended for phone validation. The `unique` rule considers the first occurrence valid and subsequent occurrences duplicates.

## 7. Running the Application

Start the application from the project root directory:

```bash
python main.py
```

The application will interactively ask for the input file and configuration file paths.

Example:

```text
=======================================================
          AUTOMATED DATA VALIDATION TOOL
=======================================================
Validate CSV and Excel files using configurable rules.
=======================================================

Enter the input CSV or Excel file path:
data/input/employees.csv

Enter the JSON configuration file path:
config/employee_rules.json
```

The application then performs the following operations:

1. Reads the input file.
2. Loads and validates the JSON configuration.
3. Checks configured and unknown columns.
4. Validates individual records.
5. Detects duplicate values.
6. Separates valid and invalid records.
7. Generates CSV and Excel reports.
8. Displays the validation summary.

## 8. Generated Reports

Generated reports are stored inside:

```text
data/output/
```

### CSV Reports

**Valid records:**

```text
valid_records_<timestamp>.csv
```

Contains records that passed all configured validation rules.

**Invalid records:**

```text
invalid_records_<timestamp>.csv
```

Contains invalid records along with their validation errors and record numbers.

### Excel Report

```text
validation_results_<timestamp>.xlsx
```

The Excel workbook contains two worksheets:

- `Valid Records`
- `Invalid Records`

### Example validation error

```text
Age: Value must be at least 18.
Email: Invalid email format.
Phone: Invalid phone number.
```

## 9. Validation Summary

After processing, the application displays a summary containing:

| Metric | Description |
|---|---|
| Total Records | Total records processed |
| Valid Records | Records that passed validation |
| Invalid Records | Records containing validation errors |
| Total Failures | Total individual validation errors |
| Valid Percentage | Percentage of valid records |
| Invalid Percentage | Percentage of invalid records |
| Missing Columns | Configured columns absent from input |
| Unknown Columns | Input columns without configured rules |

Example:

```text
==================================================
           DATA VALIDATION SUMMARY
==================================================
Total Records       : 15
Valid Records       : 5
Invalid Records     : 10
Total Failures      : 12
--------------------------------------------------
Valid Percentage    : 33.33%
Invalid Percentage  : 66.67%
--------------------------------------------------
Missing Columns     : []
Unknown Columns     : []
==================================================
```

## 10. Running Tests

The project uses Pytest for automated testing.

Run all tests:

```bash
pytest -v
```

Run tests for an individual module:

```bash
pytest tests/test_file_reader.py -v
```

```bash
pytest tests/test_config_loader.py -v
```

```bash
pytest tests/test_validators.py -v
```

```bash
pytest tests/test_duplicate_validator.py -v
```

```bash
pytest tests/test_validation_engine.py -v
```

```bash
pytest tests/test_report_generator.py -v
```

```bash
pytest tests/test_summary_generator.py -v
```

## 11. Logging and Error Handling

The application uses Python's built-in logging module.

Log files are maintained inside:

```text
logs/application.log
```

The application handles errors such as:

- Missing input files
- Unsupported file formats
- Empty datasets
- Invalid JSON configuration
- Invalid validation rules
- File processing failures
- Report generation failures

Custom exceptions are defined in:

```text
src/exceptions.py
```

## 12. Design and Architecture

The application follows a modular architecture. Each module is responsible for a specific operation.

| Module | Responsibility |
|---|---|
| `file_reader.py` | Reads CSV and Excel files |
| `config_loader.py` | Loads and validates JSON configuration |
| `validators.py` | Implements reusable field validation functions |
| `duplicate_validator.py` | Detects duplicate values |
| `validation_engine.py` | Coordinates record-level validation |
| `report_generator.py` | Generates CSV and Excel reports |
| `summary_generator.py` | Generates and displays validation statistics |
| `logger.py` | Configures application logging |
| `exceptions.py` | Defines custom application exceptions |
| `main.py` | Integrates the application workflow |

## 13. Future Enhancements

Potential improvements include:

- Interactive configuration creation.
- Support for additional validation rules.
- Configurable duplicate-handling strategies.
- HTML validation reports.
- More detailed validation statistics.
- Progress indicators for large datasets.
- Improved Excel report formatting.
- Parallel processing for large input files.

## 14. License

This project is intended for educational and portfolio development purposes.

---

**Automated Data Validation Tool**

Built with Python, Pandas, OpenPyXL, Regular Expressions, JSON, and Pytest.
