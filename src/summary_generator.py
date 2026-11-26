
from src.logger import get_logger
from src.validation_engine import ValidationResult


logger = get_logger(__name__)


def generate_validation_summary(
    result: ValidationResult
) -> dict:
    """
    Generate a summary of the validation results.
    """

    total_records = (
        len(result.valid_records) +
        len(result.invalid_records)
    )

    valid_records = len(result.valid_records)
    invalid_records = len(result.invalid_records)

    valid_percentage = (
        (valid_records / total_records) * 100
        if total_records > 0
        else 0.0
    )

    invalid_percentage = (
        (invalid_records / total_records) * 100
        if total_records > 0
        else 0.0
    )

    summary = {
        "total_records": total_records,
        "valid_records": valid_records,
        "invalid_records": invalid_records,
        "total_failures": result.total_failures,
        "valid_percentage": round(valid_percentage, 2),
        "invalid_percentage": round(invalid_percentage, 2),
        "missing_columns": result.missing_columns,
        "unknown_columns": result.unknown_columns
    }

    logger.info(
        "Validation summary generated successfully."
    )

    return summary


def display_validation_summary(summary: dict) -> None:
    """
    Display validation summary in the terminal.
    """

    print("\n" + "=" * 50)
    print("           DATA VALIDATION SUMMARY")
    print("=" * 50)

    print(f"Total Records       : {summary['total_records']}")
    print(f"Valid Records       : {summary['valid_records']}")
    print(f"Invalid Records     : {summary['invalid_records']}")
    print(f"Total Failures      : {summary['total_failures']}")

    print("-" * 50)

    print(f"Valid Percentage    : {summary['valid_percentage']}%")
    print(f"Invalid Percentage  : {summary['invalid_percentage']}%")

    print("-" * 50)

    print(f"Missing Columns     : {summary['missing_columns']}")
    print(f"Unknown Columns     : {summary['unknown_columns']}")

    print("=" * 50)
