
from pathlib import Path
from datetime import datetime

import pandas as pd

from src.exceptions import FileProcessingError
from src.logger import get_logger
from src.validation_engine import ValidationResult


logger = get_logger(__name__)


def prepare_export_dataframe(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    Prepare a copy of the dataframe for report export.

    Convert validation error lists into readable strings.
    """

    export_dataframe = dataframe.copy()

    if "validation_errors" in export_dataframe.columns:
        export_dataframe["validation_errors"] = (
            export_dataframe["validation_errors"].apply(
                lambda errors: " | ".join(errors)
                if isinstance(errors, list)
                else errors
            )
        )

    return export_dataframe


def generate_csv_reports(
    result: ValidationResult,
    output_directory: str | Path
) -> dict[str, Path]:
    """
    Generate separate CSV reports for valid and invalid records.
    """

    output_path = Path(output_directory)

    try:
        output_path.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        valid_file = output_path / f"valid_records_{timestamp}.csv"
        invalid_file = output_path / f"invalid_records_{timestamp}.csv"

        valid_dataframe = prepare_export_dataframe(
            result.valid_records
        )

        invalid_dataframe = prepare_export_dataframe(
            result.invalid_records
        )

        valid_dataframe.to_csv(valid_file, index=False)
        invalid_dataframe.to_csv(invalid_file, index=False)

        logger.info("CSV reports generated successfully.")

        return {
            "valid_csv": valid_file,
            "invalid_csv": invalid_file
        }

    except (OSError, PermissionError) as error:
        logger.exception("Failed to generate CSV reports.")
        raise FileProcessingError(
            "Unable to generate CSV reports."
        ) from error

    except Exception as error:
        logger.exception("Unexpected error while generating CSV reports.")
        raise FileProcessingError(
            "Unexpected error while generating CSV reports."
        ) from error


def generate_excel_report(
    result: ValidationResult,
    output_directory: str | Path
) -> Path:
    """
    Generate an Excel workbook containing valid and invalid records.
    """

    output_path = Path(output_directory)

    try:
        output_path.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        excel_file = output_path / (
            f"validation_results_{timestamp}.xlsx"
        )

        valid_dataframe = prepare_export_dataframe(
            result.valid_records
        )

        invalid_dataframe = prepare_export_dataframe(
            result.invalid_records
        )

        with pd.ExcelWriter(
            excel_file,
            engine="openpyxl"
        ) as writer:

            valid_dataframe.to_excel(
                writer,
                sheet_name="Valid Records",
                index=False
            )

            invalid_dataframe.to_excel(
                writer,
                sheet_name="Invalid Records",
                index=False
            )

        logger.info("Excel report generated: %s", excel_file)

        return excel_file

    except (OSError, PermissionError) as error:
        logger.exception("Failed to generate Excel report.")
        raise FileProcessingError(
            "Unable to generate Excel report."
        ) from error

    except Exception as error:
        logger.exception("Unexpected error while generating Excel report.")
        raise FileProcessingError(
            "Unexpected error while generating Excel report."
        ) from error


def generate_reports(
    result: ValidationResult,
    output_directory: str | Path
) -> dict[str, Path]:
    """
    Generate all supported validation reports.
    """

    logger.info("Starting report generation.")

    csv_reports = generate_csv_reports(
        result,
        output_directory
    )

    excel_report = generate_excel_report(
        result,
        output_directory
    )

    reports = {
        **csv_reports,
        "excel_report": excel_report
    }

    logger.info("All validation reports generated successfully.")

    return reports
