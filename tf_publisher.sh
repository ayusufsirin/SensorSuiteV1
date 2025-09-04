#!/bin/bash

source /opt/ros/noetic/setup.bash

# Function to clean up background processes
cleanup() {
    echo "Killing all background processes..."
    kill $(jobs -p)
    exit 0
}

# Trap SIGINT (Ctrl+C) and call cleanup
trap cleanup SIGINT

# https://ucr-robotics.github.io/Citrus-Farm-Dataset/calibration.html
rosrun tf static_transform_publisher 0 0 0 0 0 0 map odom 100&
#python3 $(dirname $0)/odom_to_tf.py&
# rosrun tf2_ros static_transform_publisher x y z qx qy qz qw parent child
# rosrun tf2_ros static_transform_publisher x y z roll pitch yaw parent child
rosrun tf2_ros static_transform_publisher 0.0000  0.0000  0.0000  0.0000 0.0000  0.0000  1.0000  base_link        velodyne&
rosrun tf2_ros static_transform_publisher 0.0000 0.0000  0.0000  0.0000 0.0000  0.0000  1.0000  velodyne         gps_rtk&
rosrun tf2_ros static_transform_publisher 0.0000  0.1000  0.0000 0.0000 0.0000 0.0000  1.0000 velodyne         zed_base_link&
rosrun tf2_ros static_transform_publisher 0.0000 0.0000  0.0000 0.0000 0.0000 0.0000  1.0000     zed_base_link  zed_rgb_left&
rosrun tf2_ros static_transform_publisher 0.0000 0.0000  0.0000 0.0000 0.0000 0.0000  1.0000     zed_base_link  zed_left_camera_optical_frame&
rosrun tf2_ros static_transform_publisher 0.0000 0.0000  0.0000 0.0000 0.0000 0.0000  1.0000     zed_base_link  zed_imu_link&
# 12 cm between left and right cameras
rosrun tf2_ros static_transform_publisher 0.1200  0.0000 0.0000 0.0000 0.0000  0.0000  1.0000  zed_rgb_left   zed_rgb_right&

# Wait for background processes to finish
wait

