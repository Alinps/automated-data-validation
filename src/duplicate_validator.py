import pandas as pd

from src.logger import get_logger

logger = get_logger(__name__)


def find_duplicates(
    dataframe: pd.DataFrame,
    column: str
) -> pd.Series:
    """
    Return a boolean Series identifying duplicate values.

    The first occurrence is considered valid.
    Subsequent occurrences are considered duplicates.
    """

    if column not in dataframe.columns:
        logger.warning(
            "Cannot check duplicates. Column '%s' does not exist.",
            column
        )

        return pd.Series(False, index=dataframe.index)

    duplicates = dataframe[column].duplicated(keep="first")

    # Missing values should not be considered duplicates.
    duplicates = duplicates & dataframe[column].notna()

    logger.info(
        "Found %d duplicate values in column '%s'.",
        duplicates.sum(),
        column
    )

    return duplicates


def validate_unique_columns(
    dataframe: pd.DataFrame,
    configuration: dict
) -> dict[str, pd.Series]:
    """
    Check all columns configured with unique=True.

    Returns:
        Dictionary containing column names and duplicate masks.
    """

    duplicate_results = {}

    for column, rules in configuration.items():

        if rules.get("unique") is True:

            duplicate_results[column] = find_duplicates(
                dataframe,
                column
            )

    return duplicate_results