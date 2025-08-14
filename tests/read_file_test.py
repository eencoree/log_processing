import pytest

from exceptions import FileDoesNotExistError, JsonDecodeError
from main import read_log


def test_read_log(global_config, config_args_1, config_args_2, config_args_joint):
    test_correct_data_1 = read_log(global_config.parse_args(config_args_1).file)
    test_correct_data_2 = read_log(global_config.parse_args(config_args_2).file)
    test_correct_data_joint = read_log(global_config.parse_args(config_args_joint).file)

    all_correct_data = (test_correct_data_1, test_correct_data_2, test_correct_data_joint)

    for correct_data in all_correct_data:
        assert isinstance(correct_data, list)
        for data in correct_data:
            assert isinstance(data, dict)


def test_read_log_incorrect_filepath(global_config):
    incorrect_filepath = global_config.parse_args(['--file', '../data/report.log', '--report', 'average']).file

    with pytest.raises(FileDoesNotExistError):
        read_log(incorrect_filepath)


def test_read_log_incorrect_data(global_config):
    incorrect_data_filepath = global_config.parse_args(['--file', '../data/incorrect_data.log', '--report', 'average']).file

    with pytest.raises(JsonDecodeError):
        read_log(incorrect_data_filepath)