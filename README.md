# Sensor Suite V1

Current dependencies:

- ROS Noetic
- Ubuntu 20.04
- Python 3.8.10

Hardware:

- Velodyne VLP-16
- StereoLabs ZED1

```bash
roscore
```

```bash
rosparam set use_sim_time true
./tf_publisher.sh
```

```bash
source /opt/ros/noetic/setup.bash
rosparam set use_sim_time true
rosbag play 2023-09-12-15-33-07.bag -l
```

```bash
source /opt/ros/noetic/setup.bash
rviz -d rviz.rviz
```

```bash
python3 meas_topic_stats.py
```