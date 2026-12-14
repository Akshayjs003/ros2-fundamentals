from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    threshold = LaunchConfiguration('threshold')
    period_s = LaunchConfiguration('period_s')

    return LaunchDescription([
        DeclareLaunchArgument('threshold', default_value='28.0',
                              description='Fan switch-on temperature in °C'),
        DeclareLaunchArgument('period_s', default_value='1.0',
                              description='Seconds between temperature readings'),
        Node(
            package='sensor_py',
            executable='temperature_publisher',
            name='temperature_publisher',
            output='screen',
            parameters=[{'period_s': ParameterValue(period_s, value_type=float)}],
        ),
        Node(
            package='sensor_py',
            executable='fan_controller',
            name='fan_controller',
            output='screen',
            parameters=[{'threshold': ParameterValue(threshold, value_type=float)}],
        ),
    ])
