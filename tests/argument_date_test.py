from datetime import datetime

import pytest

from commands import DateFilter
from exceptions import InvalidDateFormatError, DATE_FORMAT
from main import read_log, build_commands
from tests.conftest import config_args_1, global_config


@pytest.mark.parametrize(
    "date",
    [
        '2025-01-15',
        '2024-02-29',
        '2023-12-31',
        '2022-06-05',
        '2020-11-09',
    ]
)
def test_correct_date(global_config, config_args_1, date):
    try:
        args = global_config.parse_args(config_args_1 + ['--date', date])
        read_log(args.file)
        build_commands(args)
    except ValueError:
        pytest.fail('ValueError')


@pytest.mark.parametrize(
    "invalid_date",
    [
        '2025-02-30',
        '2024-13-01',
        '2023-00-10',
        '2022-06-00',
        '2021/04/25',
        '2021/13/31',
        '30-04-2024',
    ]
)
def test_incorrect_date(global_config, config_args_1, invalid_date):
    with pytest.raises(InvalidDateFormatError):
        args = global_config.parse_args(config_args_1 + ['--date', invalid_date])
        read_log(args.file)
        build_commands(args)


def test_correct_date_filter(global_config, config_args_1):
    args = global_config.parse_args(config_args_1 + ['--date', '2025-06-22'])
    data = read_log(args.file)
    date_filter = DateFilter(args.date)
    filtered_data = date_filter.execute(data)
    for elem in filtered_data:
        assert datetime.fromisoformat(elem['@timestamp']).strftime(DATE_FORMAT) == args.date

def test_non_exist_date_filter(global_config, config_args_1):
    args = global_config.parse_args(config_args_1 + ['--date', '2025-05-22'])
    data = read_log(args.file)
    date_filter = DateFilter(args.date)
    filtered_data = date_filter.execute(data)
    assert not filtered_data