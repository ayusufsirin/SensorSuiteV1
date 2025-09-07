- https://wiki.ros.org/catkin/Tutorials/create_a_workspace
- https://wiki.ros.org/imu_filter_madgwick
- https://robotics.stackexchange.com/questions/85025/using-ekf-localization-node-from-robot-localization-package-for-imu-only-navigat
- https://docs.ros.org/en/melodic/api/robot_localization/html/state_estimation_nodes.html

```bash
rosparam set use_sim_time true
rosrun tf2_ros static_transform_publisher 0 0 0  0 0 0 1  base_link imu_link
```

```bash
rosparam set use_sim_time true
roslaunch imu2odom imu2odom.launch
```