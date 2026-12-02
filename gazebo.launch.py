from launch import LaunchDescription
from launch.actions import ExecuteProcess, SetEnvironmentVariable
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from ament_index_python.packages import get_package_share_directory, get_package_prefix
import os


def generate_launch_description():

    package_path = get_package_share_directory('rosbotxl')
    urdf_path = os.path.join(package_path, 'urdf', 'rosbotxl.urdf')

    with open(urdf_path, 'r') as file:
        robot_description = file.read()

    # Lets Gazebo resolve model://rosbotxl/meshes/...
    set_res_path = SetEnvironmentVariable(
        name='IGN_GAZEBO_RESOURCE_PATH',
        value=os.path.join(get_package_prefix('rosbotxl'), 'share')
    )

    gazebo = ExecuteProcess(
        cmd=['ign', 'gazebo', '-r', 'empty.sdf'],
        output='screen'
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        parameters=[{
            'robot_description': ParameterValue(robot_description, value_type=str),
            'use_sim_time': True
        }]
    )

    # Spawns the robot using Ignition's own create tool, no ros_ign package needed
    spawn = Node(
        package='ros_ign_gazebo',
        executable='create',
        arguments=['-topic', 'robot_description',
                   '-name', 'rosbotxl',
                   '-z', '0.2'],
        output='screen'
    )

    return LaunchDescription([
        set_res_path,
        gazebo,
        robot_state_publisher,
        spawn
    ])
