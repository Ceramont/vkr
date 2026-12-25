cmake_minimum_required(VERSION 3.0.2)
project(pub_goal)

find_package(catkin REQUIRED COMPONENTS
  actionlib
  actionlib_msgs
  move_base_msgs
  nav_msgs
  rospy
)
catkin_package(CATKIN_DEPENDS actionlib actionlib_msgs move_base_msgs nav_msgs rospy)

catkin_install_python(PROGRAMS
  src/publisher.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)

install(FILES src/ui1.py
  DESTINATION ${CATKIN_PACKAGE_PYTHON_DESTINATION}
)
