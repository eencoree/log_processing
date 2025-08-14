"""
This module runs the log file analysis script with additional parameters:

    --date: allows you to analyze data by date,
    --report: generates a report with a list of endpoints, the number of requests for each endpoint,
     and the average response time.
"""

import argparse
import json
import sys
from datetime import datetime
from typing import List

import tabulate

from commands import Command, ReportAverage, DateFilter
from exceptions import (
    DATE_FORMAT,
    UnknownArgsError,
    FileDoesNotExistError,
    AllDataType,
    JsonDecodeError,
    InvalidDateFormatError,
    InvalidReportTypeError,
    ReportType,
)


class CustomArgumentParser(argparse.ArgumentParser):
    """
    Custom argument parser.
    """

    def error(self, message):
        """
        Overriding the method to raise ValueError instead of the native SystemExit.
        """
        raise ValueError(message)


def print_table(data_dict: ReportType) -> None:
    """
    Prints the transmitted table in dictionary format
    to the console using the library "tabulate"
    """
    print(
        tabulate.tabulate(
            data_dict, headers=list(data_dict.keys()), tablefmt="simple", showindex=True
        )
    )


def init_parser_args() -> CustomArgumentParser:
    """
    Adds new arguments for parsing required functional methods

    :return:  object ArgumentParser with arguments
    """
    arg_parser = CustomArgumentParser(
        prog="log_processing",
        description="A simple log processing tool",
        allow_abbrev=False,
    )

    arg_parser.add_argument(
        "--file",
        required=True,
        nargs="*",
        type=str,
        help="The log file(s) to process",
    )

    arg_parser.add_argument(
        "--report",
        required=True,
        type=str,
        help="Report type. " "Available arguments: 'average'",
    )

    arg_parser.add_argument(
        "--date",
        type=str,
        help="The date to filter the data from",
    )

    return arg_parser


def read_log(file_parse: str) -> AllDataType:
    """
    Reads the file and fills the list with dictionaries.

    :param file_parse: the log file that contains the data
    :return: a list of dictionaries with all the data from the file(s)
    """
    try:
        all_data = []
        for file in file_parse:
            with open(file, "r", encoding="utf-8") as log_file:
                all_data += [json.loads(line) for line in log_file.readlines()]
        return all_data
    except FileNotFoundError as exc:
        raise FileDoesNotExistError(file) from exc
    except json.JSONDecodeError as exc:
        raise JsonDecodeError(exc.msg) from exc


def build_commands(parsed_args: argparse) -> List[Command]:
    """
    Determines the order of commands, initializes them,
    and writes them to the list of commands in order.
    :param parsed_args: command line arguments
    :return: list of commands
    """
    commands = []
    if parsed_args.date:
        try:
            datetime.strptime(parsed_args.date, DATE_FORMAT)
            commands.append(DateFilter(parsed_args.date))
        except ValueError as exc:
            raise InvalidDateFormatError(parsed_args.date) from exc

    match parsed_args.report:
        case "average":
            commands.append(ReportAverage())
        case _:
            raise InvalidReportTypeError(parsed_args.report)

    return commands


def data_processing(data: AllDataType, commands: List[Command]) -> ReportType:
    """
    Executes commands sequentially from the list of commands.
    :param data: a list of dictionaries with all the data
    :param commands: a list of commands
    :return: data for displaying the report
    """
    for cmd in commands:
        data = cmd.execute(data)
    return data


def main():
    """
    Initializes the arguments of the parser, reads the data file,
    performs data processing in accordance with the transmitted arguments,
    and outputs the processed data to the console as a table.
    """
    parser = init_parser_args()

    try:
        args, unknown_args = parser.parse_known_args()
    except ValueError as exc:
        raise UnknownArgsError(sys.argv[1:]) from exc
    if unknown_args:
        raise UnknownArgsError(unknown_args)

    try:
        data = read_log(args.file)
        cmds = build_commands(args)
        data = data_processing(data, cmds)
        print_table(data)
    except Exception as exc:
        print(f"Error: {exc}")


if __name__ == "__main__":
    main()
