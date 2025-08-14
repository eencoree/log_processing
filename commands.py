"""
The module implements commands for sequential execution during file(s) processing.
"""

from abc import ABC, abstractmethod
from collections import defaultdict
from datetime import datetime

from exceptions import DATE_FORMAT, AllDataType, ReportType


class Command(ABC):
    """
    Abstract base class for commands.
    """

    @abstractmethod
    def execute(self, data: AllDataType):
        """
        Executes a specific command.
        """


class ReportAverage(Command):
    """
    A class for preparing data for displaying the report.
    """

    @staticmethod
    def sort_by_column(data: ReportType, column: str, desc: bool = True) -> ReportType:
        """
        Sorts the data in ascending or descending order of the column.
        :param data: dictionary for displaying data
        :param column: column for sorting
        :param desc: sort order, by default in descending order
        :return: sorted data
        """
        if column not in data:
            raise ValueError()

        dict_lines = list(zip(*data.values()))
        dict_lines.sort(
            key=lambda line: line[list(data.keys()).index(column)],
            reverse=desc,
        )
        sorted_data = dict(zip(data.keys(), map(list, zip(*dict_lines))))
        return sorted_data

    def execute(self, data: AllDataType) -> ReportType:
        """
        Prepares data for the report:
        selecting unique URLs,
        the total number of requests,
        and the average response time.
        :param data: list of dictionaries
        :return: prepared data
        """
        report_data = defaultdict(list)
        report_data["handler"] = list(set(data_elem["url"] for data_elem in data))
        report_data["total"] = [
            [data_elem["url"] for data_elem in data].count(url)
            for url in report_data["handler"]
        ]
        report_data["avg_response_time"] = []
        for url, total_requests in zip(report_data["handler"], report_data["total"]):
            url_total_response_time = sum(
                data_dict["response_time"]
                for data_dict in data if data_dict['url'] == url
            )
            url_avg_response_time = round(url_total_response_time / total_requests, 3)
            report_data["avg_response_time"].append(url_avg_response_time)
        return self.sort_by_column(report_data, "total")


class DateFilter(Command):
    """
    A class for selecting data by date.
    """

    def __init__(self, date: str):
        self.date = date

    def execute(self, data: AllDataType) -> AllDataType:
        """
        Filters data by date.
        :param data: list of dictionaries
        :return: filtered data
        """
        date_data = list(
            filter(
                lambda d: datetime.fromisoformat(d["@timestamp"]).strftime(DATE_FORMAT)
                          == self.date,
                data,
            )
        )
        return date_data
