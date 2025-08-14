"""
A module for custom exceptions.
"""

from typing import List, Dict, Union

# A specific date format that the user can enter
DATE_FORMAT = "%Y-%m-%d"

AllDataType = List[Dict[str, Union[str, float, int]]]
ReportType = Dict[str, List[Union[str, float, int]]]


class UnknownArgsError(Exception):
    """
    Exception for incorrectly entered command line arguments.
    """

    def __init__(self, message_params):
        self.message_params = message_params

    def __str__(self):
        return f"Unknown arguments: {self.message_params}"


class FileDoesNotExistError(FileNotFoundError):
    """
    Exception for non-existent file.
    """

    def __init__(self, filename: str):
        self.filename = filename

    def __str__(self):
        return f"File {self.filename} not found"


class JsonDecodeError(Exception):
    """
    Exception when reading json data.
    """

    def __init__(self, error_message):
        self.error_message = error_message

    def __str__(self):
        return f"JSON decode error: {self.error_message}"


class InvalidDateFormatError(ValueError):
    """
    Exception for invalid date format.
    """

    def __init__(self, date: str):
        self.date = date

    def __str__(self):
        return f"Invalid date format: {self.date}. Expected YYYY-MM-DD format"


class InvalidReportTypeError(ValueError):
    """
    Exception for incorrect report type.
    """

    def __init__(self, report: str):
        self.report = report

    def __str__(self):
        return f"Invalid report type: {self.report}. Valid report types are ['average']"
