
import pandas as pd
import pytest

from src.file_reader import read_input_file

from src.exceptions import (
    FileProcessingError,
    UnsupportedFileFormatError,
    EmptyDatasetError,
)


def test_read_csv_file(tmp_path):

    file_path = tmp_path / "employees.csv"

    dataframe = pd.DataFrame({
        "Name": ["Arun", "Meera"],
        "Age": [25, 30]
    })

    dataframe.to_csv(file_path, index=False)

    result = read_input_file(file_path)

    assert isinstance(result, pd.DataFrame)
    assert len(result) == 2
    assert list(result.columns) == ["Name", "Age"]


def test_read_excel_file(tmp_path):

    file_path = tmp_path / "employees.xlsx"

    dataframe = pd.DataFrame({
        "Name": ["Arun", "Meera"],
        "Age": [25, 30]
    })

    dataframe.to_excel(file_path, index=False)

    result = read_input_file(file_path)

    assert isinstance(result, pd.DataFrame)
    assert len(result) == 2


def test_missing_file():

    with pytest.raises(FileProcessingError):

        read_input_file("missing.csv")


def test_unsupported_file_format(tmp_path):

    file_path = tmp_path / "employees.txt"

    file_path.write_text("Sample data")

    with pytest.raises(UnsupportedFileFormatError):

        read_input_file(file_path)


def test_empty_csv_file(tmp_path):

    file_path = tmp_path / "empty.csv"

    pd.DataFrame().to_csv(file_path, index=False)

    with pytest.raises(EmptyDatasetError):

        read_input_file(file_path)


def test_path_is_directory(tmp_path):

    with pytest.raises(FileProcessingError):

        read_input_file(tmp_path)



def test_empty_excel_file(tmp_path):

    file_path = tmp_path / "empty.xlsx"

    dataframe = pd.DataFrame(columns=["Name", "Age"])

    dataframe.to_excel(file_path, index=False)

    with pytest.raises(EmptyDatasetError):
        read_input_file(file_path)