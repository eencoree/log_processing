from main import read_log, build_commands, data_processing


def test_data_processing(global_config, config_args_1, config_args_2, config_args_joint):
    args_1 = global_config.parse_args(config_args_1)
    args_2 = global_config.parse_args(config_args_2)
    args_joint = global_config.parse_args(config_args_joint)

    data_1 = read_log(args_1.file)
    data_2 = read_log(args_2.file)
    data_joint = read_log(args_joint.file)

    cmds_1 = build_commands(args_1)
    cmds_2 = build_commands(args_2)
    cmds_joint = build_commands(args_joint)

    processed_data_1 = data_processing(data_1, cmds_1)
    processed_data_2 = data_processing(data_2, cmds_2)
    processed_data_joint = data_processing(data_joint, cmds_joint)

    assert set(processed_data_1['handler'] + processed_data_2['handler']) == set(processed_data_joint['handler'])
    for idx, handler in enumerate(processed_data_joint['handler']):
        total_1 = total_2 = 0
        if handler in processed_data_1['handler']:
            idx_handler_1 = processed_data_1['handler'].index(handler)
            total_1 = processed_data_1['total'][idx_handler_1]
            avg_1 = processed_data_1['avg_response_time'][idx_handler_1]

        if handler in processed_data_2['handler']:
            idx_handler_2 = processed_data_2['handler'].index(handler)
            total_2 = processed_data_2['total'][idx_handler_2]
            avg_2 = processed_data_2['avg_response_time'][idx_handler_2]

        assert total_1 + total_2 == processed_data_joint['total'][idx]
        assert round((avg_1 * total_1 + avg_2 * total_2) / (total_1 + total_2), 3) == processed_data_joint['avg_response_time'][idx]