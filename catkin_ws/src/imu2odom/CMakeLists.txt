cmake_minimum_required(VERSION 3.0.2)
project(imu2odom)

find_package(catkin REQUIRED COMPONENTS
  rospy roscpp sensor_msgs geometry_msgs nav_msgs tf2_ros
)

catkin_package()

# Install launch & config so others can find them via $(find imu2odom)
install(DIRECTORY launch config
  DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}
)

catkin_install_python(PROGRAMS scripts/imu_sanitize.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)

