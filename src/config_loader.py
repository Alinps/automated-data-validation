
import json
from pathlib import Path
from typing import Any
import re

from src.exceptions import (
    ConfigurationError,
    ConfigurationFormatError,
    ConfigurationStructureError,
    InvalidValidationRuleError,
    FileProcessingError,
)

from src.logger import get_logger


logger = get_logger(__name__)


SUPPORTED_TYPES = {
    "email",
    "phone",
    "integer",
    "numeric",
    "string",
}


ALLOWED_RULES = {
    "required",
    "type",
    "min",
    "max",
    "allowed_values",
    "unique",
    "pattern",
}


def validate_configuration(
    configuration: dict[str, Any]
) -> None:
    """
    Validate the structure and rules of a configuration.

    Args:
        configuration: Parsed JSON configuration.

    Raises:
        ConfigurationStructureError:
            If the configuration structure is invalid.

        InvalidValidationRuleError:
            If a rule definition is invalid.
    """

    if not isinstance(configuration, dict):
        raise ConfigurationStructureError(
            "Configuration must be a JSON object."
        )

    if not configuration:
        raise ConfigurationStructureError(
            "Configuration cannot be empty."
        )

    for column, rules in configuration.items():

        if not isinstance(column, str) or not column.strip():
            raise ConfigurationStructureError(
                "Column names must be non-empty strings."
            )

        if not isinstance(rules, dict):
            raise ConfigurationStructureError(
                f"Rules for column '{column}' must be an object."
            )

        unknown_rules = set(rules) - ALLOWED_RULES

        if unknown_rules:
            raise InvalidValidationRuleError(
                f"Unknown rules for '{column}': "
                f"{sorted(unknown_rules)}"
            )

        # Validate required rule
        if "required" in rules:
            if not isinstance(rules["required"], bool):
                raise InvalidValidationRuleError(
                    f"'required' for '{column}' must be boolean."
                )

        # Validate data type
        if "type" in rules:
            if rules["type"] not in SUPPORTED_TYPES:
                raise InvalidValidationRuleError(
                    f"Unsupported type for '{column}': "
                    f"{rules['type']}"
                )
        if "pattern" in rules:

            if rules.get("type") != "phone":
                raise InvalidValidationRuleError(
                    f"'pattern' for '{column}' requires phone type."
                )

            if not isinstance(rules["pattern"], str):
                raise InvalidValidationRuleError(
                    f"'pattern' for '{column}' must be a string."
                )

            try:
                re.compile(rules["pattern"])
            except re.error as error:
                raise InvalidValidationRuleError(
                    f"Invalid regex pattern for '{column}': {error}"
                ) from error

        # Validate minimum and maximum values
        for key in ("min", "max"):
            if key in rules:
                value = rules[key]

                if (
                    isinstance(value, bool)
                    or not isinstance(value, (int, float))
                ):
                    raise InvalidValidationRuleError(
                        f"'{key}' for '{column}' must be numeric."
                    )

        if "min" in rules and "max" in rules:
            if rules["min"] > rules["max"]:
                raise InvalidValidationRuleError(
                    f"Minimum cannot exceed maximum for '{column}'."
                )

        # Validate allowed values
        if "allowed_values" in rules:
            values = rules["allowed_values"]

            if not isinstance(values, list) or not values:
                raise InvalidValidationRuleError(
                    f"'allowed_values' for '{column}' "
                    "must be a non-empty list."
                )

        # Validate uniqueness flag
        if "unique" in rules:
            if not isinstance(rules["unique"], bool):
                raise InvalidValidationRuleError(
                    f"'unique' for '{column}' must be boolean."
                )

        # Validate type-specific rule combinations
        if "min" in rules or "max" in rules:
            if rules.get("type") not in {"integer", "numeric"}:
                raise InvalidValidationRuleError(
                    f"Numeric range rules for '{column}' "
                    "require integer or numeric type."
                )

    logger.info("Configuration structure validated successfully.")


def load_configuration(
    config_path: str | Path
) -> dict[str, Any]:
    """
    Load and validate a JSON configuration file.

    Args:
        config_path: Path to JSON configuration.

    Returns:
        Validated configuration dictionary.

    Raises:
        FileProcessingError:
            If the configuration file does not exist.

        ConfigurationFormatError:
            If JSON syntax is invalid.

        ConfigurationError:
            If configuration rules are invalid.
    """

    path = Path(config_path)

    logger.info("Loading configuration: %s", path)

    if not path.exists():
        raise FileProcessingError(
            f"Configuration file not found: {path}"
        )

    if not path.is_file():
        raise FileProcessingError(
            f"Configuration path is not a file: {path}"
        )

    if path.suffix.lower() != ".json":
        raise ConfigurationFormatError(
            "Configuration file must have a .json extension."
        )

    try:
        with path.open("r", encoding="utf-8") as file:
            configuration = json.load(file)

    except json.JSONDecodeError as error:
        logger.exception("Invalid JSON configuration.")

        raise ConfigurationFormatError(
            f"Invalid JSON syntax: {error}"
        ) from error

    except OSError as error:
        logger.exception("Unable to read configuration file.")

        raise FileProcessingError(
            f"Unable to read configuration: {error}"
        ) from error

    validate_configuration(configuration)

    logger.info(
        "Configuration loaded successfully: %s",
        path.name
    )

    return configuration
