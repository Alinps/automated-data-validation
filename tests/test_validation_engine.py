import pandas as pd

from src.validation_engine import validate_dataframe


def test_all_records_valid():

    dataframe = pd.DataFrame({
        "Name": ["John", "Alice"],
        "Age": [25, 30]
    })

    configuration = {
        "Name": {"required": True},
        "Age": {
            "required": True,
            "type": "integer",
            "min": 18,
            "max": 60
        }
    }

    result = validate_dataframe(dataframe, configuration)

    assert len(result.valid_records) == 2
    assert len(result.invalid_records) == 0
    assert result.total_failures == 0


def test_invalid_records():

    dataframe = pd.DataFrame({
        "Name": ["John", None],
        "Age": [25, 15]
    })

    configuration = {
        "Name": {"required": True},
        "Age": {
            "required": True,
            "type": "integer",
            "min": 18,
            "max": 60
        }
    }

    result = validate_dataframe(dataframe, configuration)

    assert len(result.valid_records) == 1
    assert len(result.invalid_records) == 1
    assert result.total_failures == 2


def test_multiple_validation_errors():

    dataframe = pd.DataFrame({
        "Name": [None],
        "Email": ["invalid-email"]
    })

    configuration = {
        "Name": {"required": True},
        "Email": {
            "required": True,
            "type": "email"
        }
    }

    result = validate_dataframe(dataframe, configuration)

    assert len(result.invalid_records) == 1
    assert result.total_failures == 2


def test_missing_columns():

    dataframe = pd.DataFrame({
        "Name": ["John"]
    })

    configuration = {
        "Name": {"required": True},
        "Age": {"required": True}
    }

    result = validate_dataframe(dataframe, configuration)

    assert result.missing_columns == ["Age"]


def test_unknown_columns():

    dataframe = pd.DataFrame({
        "Name": ["John"],
        "Address": ["Kerala"]
    })

    configuration = {
        "Name": {"required": True}
    }

    result = validate_dataframe(dataframe, configuration)

    assert result.unknown_columns == ["Address"]


def test_original_dataframe_not_modified():

    dataframe = pd.DataFrame({
        "Name": [None]
    })

    original_columns = list(dataframe.columns)

    configuration = {
        "Name": {"required": True}
    }

    validate_dataframe(dataframe, configuration)

    assert list(dataframe.columns) == original_columns
    assert "validation_errors" not in dataframe.columns



def test_duplicate_validation():

    dataframe = pd.DataFrame({
        "Name": ["John", "Alice", "Bob"],
        "Email": [
            "john@example.com",
            "alice@example.com",
            "john@example.com"
        ]
    })

    configuration = {
        "Name": {"required": True},
        "Email": {
            "required": True,
            "type": "email",
            "unique": True
        }
    }

    result = validate_dataframe(
        dataframe,
        configuration
    )

    assert len(result.valid_records) == 2
    assert len(result.invalid_records) == 1

    assert (
        "Email: Duplicate value is not allowed."
        in result.invalid_records.iloc[0]["validation_errors"]
    )