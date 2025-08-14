import pytest

from main import init_parser_args


@pytest.fixture(scope="session")
def global_config():
    parser = init_parser_args()
    return parser


@pytest.fixture(scope="session")
def config_args_1(global_config):
    return ['--file', '../data/example1.log', '--report', 'average']

@pytest.fixture(scope="session")
def config_args_2(global_config):
    return ['--file', '../data/example2.log', '--report', 'average']


@pytest.fixture(scope="session")
def config_args_joint(global_config):
    return ['--file', '../data/example1.log', '../data/example2.log', '--report', 'average']
