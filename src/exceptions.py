"""
Custom exceptions for the Excel processing tool.
"""


class ExcelToolError(Exception):
    """Base exception class for Excel tool errors."""
    pass


class ConfigError(ExcelToolError):
    """Raised when there are configuration-related errors."""
    pass


class FileError(ExcelToolError):
    """Raised when there are file-related errors."""
    pass


class ColumnError(ExcelToolError):
    """Raised when there are column-related errors."""
    pass


class ProcessingError(ExcelToolError):
    """Raised when there are data processing errors."""
    pass