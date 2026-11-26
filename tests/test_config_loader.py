
import json

import pytest

from src.config_loader import (
    load_configuration,
    validate_configuration,
)

from src.exceptions import (
    ConfigurationFormatError,
    ConfigurationStructureError,
    InvalidValidationRuleError,
    FileProcessingError,
)


def test_load_valid_configuration(tmp_path):

    config = {
        "Name": {
            "required": True
        },
        "Age": {
            "required": True,
            "type": "integer",
            "min": 18,
            "max": 60
        }
    }

    file_path = tmp_path / "rules.json"

    file_path.write_text(
        json.dumps(config),
        encoding="utf-8"
    )

    result = load_configuration(file_path)

    assert result == config


def test_missing_configuration_file():

    with pytest.raises(FileProcessingError):
        load_configuration("missing.json")


def test_invalid_json_configuration(tmp_path):

    file_path = tmp_path / "invalid.json"

    file_path.write_text(
        '{"Name": {"required": true',
        encoding="utf-8"
    )

    with pytest.raises(ConfigurationFormatError):
        load_configuration(file_path)


def test_empty_configuration():

    with pytest.raises(ConfigurationStructureError):
        validate_configuration({})


def test_invalid_configuration_structure():

    with pytest.raises(ConfigurationStructureError):
        validate_configuration([])


def test_invalid_required_rule():

    config = {
        "Name": {
            "required": "yes"
        }
    }

    with pytest.raises(InvalidValidationRuleError):
        validate_configuration(config)


def test_unknown_validation_rule():

    config = {
        "Name": {
            "required": True,
            "unknown_rule": True
        }
    }

    with pytest.raises(InvalidValidationRuleError):
        validate_configuration(config)


def test_invalid_numeric_range():

    config = {
        "Age": {
            "type": "integer",
            "min": 60,
            "max": 18
        }
    }

    with pytest.raises(InvalidValidationRuleError):
        validate_configuration(config)


def test_invalid_allowed_values():

    config = {
        "Department": {
            "allowed_values": "IT"
        }
    }

    with pytest.raises(InvalidValidationRuleError):
        validate_configuration(config)


def test_unsupported_data_type():

    config = {
        "Name": {
            "type": "boolean"
        }
    }

    with pytest.raises(InvalidValidationRuleError):
        validate_configuration(config)
