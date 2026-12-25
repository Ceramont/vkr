# Ceramont/vkr

ROS 1 Gazebo MVP for an indoor mobile robot with eight range sensors, a static occupancy map, move_base navigation, and a Qt goal panel.

## Requirements

Use an Ubuntu installation with ROS Noetic and catkin. Install the ROS packages used by the launch files and Python nodes:

```bash
sudo apt update
sudo apt install ros-noetic-desktop-full ros-noetic-navigation ros-noetic-teb-local-planner ros-noetic-gazebo-ros-pkgs ros-noetic-xacro ros-noetic-cv-bridge python3-pyqt5
```

## Build

Clone this repository into the `src` directory of a catkin workspace, then build and source it:

```bash
cd ~/catkin_ws
catkin_make
source devel/setup.bash
```

## Run the MVP

Start the Gazebo world, robot, map server, range scan, move_base and goal panel together:

```bash
roslaunch robot_mod mvp.launch
```

For a headless Gazebo run, pass `gui:=false`. To also open the camera window, pass `camera_viewer:=true`:

```bash
roslaunch robot_mod mvp.launch gui:=false camera_viewer:=true
```

The goal panel buttons send poses in the `map` frame. The map and saved button coordinates are project-specific; verify that the robot starts at the configured origin and that the map matches `robot_mod/map/map1.world` before using the goals.

## Notes

- This is a simulation MVP. The map-to-odometry transform is fixed at startup; a real robot needs a localization source such as AMCL.
- The eight range sensors are represented as eight evenly spaced LaserScan samples, suitable for the bundled Gazebo model rather than a physical lidar.
