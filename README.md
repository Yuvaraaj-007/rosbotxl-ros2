# ROSbot XL: ROS 2 simulation (RViz + Gazebo)

First ROS 2 project: a SolidWorks ROSbot XL model exported to URDF, visualised in RViz,
simulated in Gazebo (Ignition Fortress) and driven with keyboard teleoperation.

Built to learn the ROS 2 environment and commands. Code was written with AI assistance.

## Requirements
- Ubuntu 22.04, ROS 2 Humble
- Ignition Gazebo Fortress
- ros-humble-ros-ign-gazebo, ros-humble-ros-ign-bridge, ros-humble-teleop-twist-keyboard

## Build
    cd ~/ros2_wr
    colcon build --packages-select rosbotxl
    source install/setup.bash

## Run
RViz:

    ros2 launch rosbotxl display.launch.py

Gazebo:

    ros2 launch rosbotxl gazebo.launch.py

Keyboard control (second terminal):

    ros2 run teleop_twist_keyboard teleop_twist_keyboard

## Status
Teleoperation is being tested. Planned next: sensors (LiDAR, IMU, camera) and obstacle avoidance.
