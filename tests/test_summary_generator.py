
import pandas as pd

from src.validation_engine import ValidationResult
from src.summary_generator import (
    generate_validation_summary,
    display_validation_summary
)


def test_generate_validation_summary():

    result = ValidationResult(
        valid_records=pd.DataFrame({
            "Name": ["John", "Alice"]
        }),
        invalid_records=pd.DataFrame({
            "Name": ["Bob"]
        }),
        missing_columns=["Age"],
        unknown_columns=["Address"],
        total_failures=2
    )

    summary = generate_validation_summary(result)

    assert summary["total_records"] == 3
    assert summary["valid_records"] == 2
    assert summary["invalid_records"] == 1
    assert summary["total_failures"] == 2

    assert summary["valid_percentage"] == 66.67
    assert summary["invalid_percentage"] == 33.33

    assert summary["missing_columns"] == ["Age"]
    assert summary["unknown_columns"] == ["Address"]


def test_empty_validation_summary():

    result = ValidationResult(
        valid_records=pd.DataFrame(),
        invalid_records=pd.DataFrame(),
        missing_columns=[],
        unknown_columns=[],
        total_failures=0
    )

    summary = generate_validation_summary(result)

    assert summary["total_records"] == 0
    assert summary["valid_records"] == 0
    assert summary["invalid_records"] == 0
    assert summary["valid_percentage"] == 0.0
    assert summary["invalid_percentage"] == 0.0


def test_display_validation_summary(capsys):

    result = ValidationResult(
        valid_records=pd.DataFrame({
            "Name": ["John"]
        }),
        invalid_records=pd.DataFrame({
            "Name": ["Alice"]
        }),
        missing_columns=[],
        unknown_columns=[],
        total_failures=1
    )

    summary = generate_validation_summary(result)

    display_validation_summary(summary)

    captured = capsys.readouterr()

    assert "DATA VALIDATION SUMMARY" in captured.out
    assert "Total Records" in captured.out
    assert "Valid Records" in captured.out
    assert "Invalid Records" in captured.out
