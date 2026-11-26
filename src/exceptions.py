
class DataValidationError(Exception):
    """Base exception for the data validation application."""


class FileProcessingError(DataValidationError):
    """Raised when an input file cannot be processed."""


class UnsupportedFileFormatError(FileProcessingError):
    """Raised when an unsupported file format is provided."""


class FileNotFoundError(FileProcessingError):
    """Raised when the input file does not exist."""


class ConfigurationError(DataValidationError):
    """Raised when the validation configuration is invalid."""


class ConfigurationFormatError(ConfigurationError):
    """Raised when the configuration file contains invalid JSON."""


class MissingColumnError(DataValidationError):
    """Raised when required columns are missing from the dataset."""


class EmptyDatasetError(DataValidationError):
    """Raised when the input dataset contains no records."""


class ConfigurationStructureError(ConfigurationError):
    """Raised when the configuration structure is invalid."""


class InvalidValidationRuleError(ConfigurationError):
    """Raised when a validation rule is unsupported or invalid."""