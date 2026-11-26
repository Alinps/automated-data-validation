
from pathlib import Path

from src.config_loader import load_configuration
from src.file_reader import read_input_file
from src.validation_engine import validate_dataframe
from src.report_generator import generate_reports
from src.summary_generator import (
    generate_validation_summary,
    display_validation_summary
)
from src.exceptions import DataValidationError
from src.logger import get_logger


logger = get_logger(__name__)

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_OUTPUT_DIR = BASE_DIR / "data" / "output"


def get_user_input(prompt: str) -> str:
    """Get non-empty input from the user."""

    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Input cannot be empty. Please try again.")


def display_welcome_message() -> None:
    """Display application welcome message."""

    print("\n" + "=" * 55)
    print("          AUTOMATED DATA VALIDATION TOOL")
    print("=" * 55)
    print("Validate CSV and Excel files using configurable rules.")
    print("=" * 55)


def run_validation() -> None:
    """Execute the complete data validation workflow."""

    try:
        display_welcome_message()

        # Step 1: Get input file.
        input_file = get_user_input(
            "\nEnter the input CSV or Excel file path: "
        )

        input_path = Path(input_file).expanduser()

        if not input_path.is_absolute():
            input_path = (Path.cwd() / input_path).resolve()

        # Step 2: Get configuration file.
        config_file = get_user_input(
            "Enter the JSON configuration file path: "
        )

        config_path = Path(config_file).expanduser()

        if not config_path.is_absolute():
            config_path = (Path.cwd() / config_path).resolve()

        # Step 3: Read input file.
        print("\nReading input file...")

        dataframe = read_input_file(input_path)

        print(
            f"Successfully loaded {len(dataframe)} records."
        )

        # Step 4: Load validation configuration.
        print("\nLoading validation configuration...")

        configuration = load_configuration(config_path)

        print("Configuration loaded successfully.")

        # Step 5: Validate records.
        print("\nValidating records...")

        result = validate_dataframe(
            dataframe,
            configuration
        )

        print("Validation completed successfully.")

        # Step 6: Generate reports.
        print("\nGenerating reports...")

        reports = generate_reports(
            result,
            DEFAULT_OUTPUT_DIR
        )

        print("Reports generated successfully.")

        # Step 7: Generate and display summary.
        summary = generate_validation_summary(result)

        display_validation_summary(summary)

        # Step 8: Display report locations.
        print("\nGENERATED REPORT LOCATIONS")
        print("-" * 55)

        for report_name, report_path in reports.items():
            print(f"{report_name:<20}: {report_path}")

        print("\nValidation process completed.")

    except DataValidationError as error:

        logger.error("Validation failed: %s", error)

        print(f"\nValidation Error: {error}")

    except KeyboardInterrupt:

        logger.warning("Application interrupted by user.")

        print("\n\nOperation cancelled by user.")

    except Exception:

        logger.exception("Unexpected application error.")

        print(
            "\nAn unexpected error occurred. "
            "Check logs/application.log for details."
        )


def main() -> None:
    """Application entry point."""

    run_validation()


if __name__ == "__main__":
    main()
