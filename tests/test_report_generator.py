
import pandas as pd
import pytest

from pathlib import Path

from src.exceptions import FileProcessingError
from src.report_generator import (
    generate_csv_reports,
    generate_excel_report,
    generate_reports
)
from src.validation_engine import ValidationResult


@pytest.fixture
def validation_result():

    valid_records = pd.DataFrame({
        "Name": ["John", "Alice"],
        "Age": [25, 30]
    })

    invalid_records = pd.DataFrame({
        "Name": ["Bob"],
        "Age": [15],
        "record_number": [3],
        "validation_errors": [
            ["Age: Value must be at least 18."]
        ]
    })

    return ValidationResult(
        valid_records=valid_records,
        invalid_records=invalid_records,
        missing_columns=[],
        unknown_columns=[],
        total_failures=1
    )


def test_generate_csv_reports(
    validation_result,
    tmp_path
):

    reports = generate_csv_reports(
        validation_result,
        tmp_path
    )

    assert reports["valid_csv"].exists()
    assert reports["invalid_csv"].exists()

    valid_data = pd.read_csv(reports["valid_csv"])
    invalid_data = pd.read_csv(reports["invalid_csv"])

    assert len(valid_data) == 2
    assert len(invalid_data) == 1

    assert "validation_errors" in invalid_data.columns


def test_generate_excel_report(
    validation_result,
    tmp_path
):

    report_path = generate_excel_report(
        validation_result,
        tmp_path
    )

    assert report_path.exists()

    excel_file = pd.ExcelFile(report_path)

    assert "Valid Records" in excel_file.sheet_names
    assert "Invalid Records" in excel_file.sheet_names


def test_generate_all_reports(
    validation_result,
    tmp_path
):

    reports = generate_reports(
        validation_result,
        tmp_path
    )

    assert len(reports) == 3

    for report_path in reports.values():
        assert report_path.exists()


def test_generate_reports_creates_directory(
    validation_result,
    tmp_path
):

    output_directory = tmp_path / "reports"

    generate_reports(
        validation_result,
        output_directory
    )

    assert output_directory.exists()


def test_original_validation_result_not_modified(
    validation_result,
    tmp_path
):

    original_errors = (
        validation_result.invalid_records
        .iloc[0]["validation_errors"]
    ).copy()

    generate_reports(
        validation_result,
        tmp_path
    )

    assert (
        validation_result.invalid_records
        .iloc[0]["validation_errors"]
        == original_errors
    )
