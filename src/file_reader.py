
from pathlib import Path

import pandas as pd

from src.exceptions import (
    FileProcessingError,
    UnsupportedFileFormatError,
    EmptyDatasetError,
)

from src.logger import get_logger
from pandas.errors import EmptyDataError


logger = get_logger(__name__)


SUPPORTED_EXTENSIONS = {".csv", ".xlsx", ".xlsm", ".xls"}


def read_input_file(file_path: str | Path) -> pd.DataFrame:
    """
    Read a CSV or Excel file and return its contents
    as a Pandas DataFrame.

    Args:
        file_path: Path to the input file.

    Returns:
        Pandas DataFrame containing the input records.

    Raises:
        FileProcessingError: If the file cannot be processed.
        UnsupportedFileFormatError: If the format is unsupported.
        EmptyDatasetError: If the dataset contains no records.
    """

    path = Path(file_path)

    logger.info("Reading input file: %s", path)

    # Check file existence
    if not path.exists():
        raise FileProcessingError(
            f"Input file does not exist: {path}"
        )

    # Check whether the path points to a file
    if not path.is_file():
        raise FileProcessingError(
            f"Input path is not a file: {path}"
        )

    # Check file extension
    extension = path.suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise UnsupportedFileFormatError(
            f"Unsupported file format: {extension}"
        )

    try:

        if extension == ".csv":
            dataframe = pd.read_csv(path)

        else:
            dataframe = pd.read_excel(
                path,
                engine="openpyxl"
            )

        # Check whether dataset contains records
        if dataframe.empty:
            raise EmptyDatasetError(
                "The input dataset contains no records."
            )

        logger.info(
            "Successfully loaded %s records from %s",
            len(dataframe),
            path.name
        )

        return dataframe

    
    except EmptyDatasetError:
        raise

    except EmptyDataError as error:
        logger.warning(
            "Input file contains no data: %s",
            path
        )

        raise EmptyDatasetError(
            "The input file contains no data."
        ) from error

    except Exception as error:
        logger.exception(
            "Failed to read input file: %s",
            path
        )

        raise FileProcessingError(
            f"Unable to process input file: {error}"
        ) from error

