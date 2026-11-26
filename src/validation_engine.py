
from dataclasses import dataclass

import pandas as pd

from src.duplicate_validator import validate_unique_columns
from src.logger import get_logger
from src.validators import validate_value


logger = get_logger(__name__)


@dataclass
class ValidationResult:
    valid_records: pd.DataFrame
    invalid_records: pd.DataFrame
    missing_columns: list[str]
    unknown_columns: list[str]
    total_failures: int


def validate_dataframe(
    dataframe: pd.DataFrame,
    configuration: dict
) -> ValidationResult:
    """
    Validate dataframe records against configured validation rules.

    Returns separate valid and invalid records, along with
    schema information and the total number of validation failures.
    """

    logger.info("Starting dataframe validation.")

    if dataframe.empty:
        logger.warning("The input dataframe contains no records.")

    configured_columns = set(configuration.keys())
    input_columns = set(dataframe.columns)

    missing_columns = sorted(configured_columns - input_columns)
    unknown_columns = sorted(input_columns - configured_columns)

    if missing_columns:
        logger.warning(
            "Missing configured columns: %s",
            missing_columns
        )

    if unknown_columns:
        logger.warning(
            "Unknown input columns: %s",
            unknown_columns
        )

    # Identify duplicate values in columns configured as unique.
    duplicate_results = validate_unique_columns(
        dataframe,
        configuration
    )

    valid_indices = []
    invalid_records = []

    total_failures = 0

    for position, (index, row) in enumerate(
        dataframe.iterrows(),
        start=1
    ):

        record_errors = []

        # Apply normal field-level validation.
        for column, rules in configuration.items():

            if column not in dataframe.columns:
                continue

            value = row[column]

            errors = validate_value(value, rules)

            for error in errors:
                record_errors.append(
                    f"{column}: {error}"
                )

        # Apply duplicate validation.
        for column, duplicate_mask in duplicate_results.items():

            if column not in dataframe.columns:
                continue

            if duplicate_mask.iloc[position - 1]:
                record_errors.append(
                    f"{column}: Duplicate value is not allowed."
                )

        if record_errors:

            total_failures += len(record_errors)

            invalid_record = row.to_dict()

            invalid_record["record_number"] = position
            invalid_record["validation_errors"] = record_errors

            invalid_records.append(invalid_record)

        else:
            valid_indices.append(index)

    valid_dataframe = dataframe.loc[valid_indices].copy()

    invalid_dataframe = pd.DataFrame(
        invalid_records,
        columns=[
            *dataframe.columns,
            "record_number",
            "validation_errors"
        ]
    )

    logger.info(
        "Validation completed. "
        "Total records: %d, Valid: %d, Invalid: %d, Failures: %d",
        len(dataframe),
        len(valid_dataframe),
        len(invalid_dataframe),
        total_failures
    )

    return ValidationResult(
        valid_records=valid_dataframe,
        invalid_records=invalid_dataframe,
        missing_columns=missing_columns,
        unknown_columns=unknown_columns,
        total_failures=total_failures
    )
