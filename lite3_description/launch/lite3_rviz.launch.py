from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():
    pkg_share = FindPackageShare('lite3_description')
    urdf_file = PathJoinSubstitution([pkg_share, 'urdf', 'Lite3_high_res.urdf.xacro'])
    rviz_config_file = PathJoinSubstitution([pkg_share, 'rviz', 'Lite3.rviz'])

    robot_description = ParameterValue(
        Command([
                'xacro ',
                urdf_file,
                ]),
        value_type=str
        )

    return LaunchDescription([
        
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[{
                'robot_description': robot_description,
                'use_sim_time': True
            }],
        ),
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui'
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            arguments=['-d', rviz_config_file],
            parameters=[{'use_sim_time': False}]
        )
        
    ])
