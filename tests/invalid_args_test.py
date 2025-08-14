import pytest

from exceptions import InvalidReportTypeError
from main import build_commands


@pytest.mark.parametrize(
    "args",
    [
        ['--filepath', '../data/report.log', '--report', 'average'],
        ['--file', '../data/report.log', '--record', 'average'],
        ['-f', '../data/report.log', '--report', 'average'],
    ]
)
def test_read_incorrect_args(global_config, args):

    with pytest.raises(ValueError):
        valid_args, unknown_args = global_config.parse_known_args(args)
        assert unknown_args is not None


def test_invalid_report_type(global_config):
    incorrect_arg = global_config.parse_args(['--file', '../data/example1.log', '--report', 'maximum'])

    with pytest.raises(InvalidReportTypeError):
        build_commands(incorrect_arg)