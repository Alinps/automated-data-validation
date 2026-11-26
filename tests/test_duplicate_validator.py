import pandas as pd

from src.duplicate_validator import (
    find_duplicates,
    validate_unique_columns
)


def test_find_duplicates():

    dataframe = pd.DataFrame({
        "Email": [
            "john@example.com",
            "alice@example.com",
            "john@example.com"
        ]
    })

    result = find_duplicates(dataframe, "Email")

    assert result.tolist() == [False, False, True]


def test_no_duplicates():

    dataframe = pd.DataFrame({
        "Email": [
            "john@example.com",
            "alice@example.com"
        ]
    })

    result = find_duplicates(dataframe, "Email")

    assert result.tolist() == [False, False]


def test_missing_values_not_duplicates():

    dataframe = pd.DataFrame({
        "Email": [
            None,
            None,
            "john@example.com"
        ]
    })

    result = find_duplicates(dataframe, "Email")

    assert result.tolist() == [False, False, False]


def test_missing_column():

    dataframe = pd.DataFrame({
        "Name": ["John", "Alice"]
    })

    result = find_duplicates(dataframe, "Email")

    assert result.tolist() == [False, False]


def test_validate_unique_columns():

    dataframe = pd.DataFrame({
        "Email": [
            "john@example.com",
            "john@example.com"
        ],
        "Department": [
            "IT",
            "IT"
        ]
    })

    configuration = {
        "Email": {"unique": True},
        "Department": {"unique": False}
    }

    result = validate_unique_columns(
        dataframe,
        configuration
    )

    assert "Email" in result
    assert "Department" not in result
    assert result["Email"].tolist() == [False, True]