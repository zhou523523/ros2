#!/usr/bin/env python3

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, TimerAction
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    launch_rviz_arg = DeclareLaunchArgument(
        "launch_rviz",
        default_value="true",
        description="Start RViz2 with the SLAM configuration.",
    )
    use_sim_time_arg = DeclareLaunchArgument(
        "use_sim_time",
        default_value="true",
        description="Use simulation clock if true.",
    )

    slam_params_file = PathJoinSubstitution(
        [
            FindPackageShare("wpr_simulation2"),
            "config",
            "slam_toolbox_mapping.yaml",
        ]
    )

    slam_cmd = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution(
                [FindPackageShare("slam_toolbox"), "launch", "online_sync_launch.py"]
            )
        ),
        launch_arguments={
            "use_sim_time": LaunchConfiguration("use_sim_time"),
            "autostart": "true",
            "slam_params_file": slam_params_file,
        }.items(),
    )

    rviz_file = PathJoinSubstitution(
        [FindPackageShare("wpr_simulation2"), "rviz", "slam.rviz"]
    )
    rviz_cmd = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        arguments=["-d", rviz_file],
        condition=IfCondition(LaunchConfiguration("launch_rviz")),
    )

    return LaunchDescription(
        [
            launch_rviz_arg,
            use_sim_time_arg,
            slam_cmd,
            TimerAction(period=2.0, actions=[rviz_cmd]),
        ]
    )
