#!/usr/bin/env python3
import rospy
from sensor_msgs.msg import Imu

def clamp_cov(diag, default):
    if len(diag) != 9: return default
    all_zero = all(abs(x) < 1e-12 for x in diag)
    return default if all_zero else diag

def cb(msg: Imu, imu_frame: str):
    # 1) Timestamp: fix zero stamps
    if msg.header.stamp.to_sec() == 0.0:
        msg.header.stamp = rospy.Time.now()

    # 2) Frame: force sensor frame (param)
    msg.header.frame_id = imu_frame

    # 3) Orientation: zero quaternion is invalid → mark as not provided
    q2 = msg.orientation.x**2 + msg.orientation.y**2 + msg.orientation.z**2 + msg.orientation.w**2
    if q2 < 1e-12:
        # REP-145: set covariance[0] = -1 to indicate "no orientation"
        msg.orientation_covariance = [-1.0,0,0, 0,0,0, 0,0,0]

    # 4) Reasonable default covariances if zeros
    # angular vel ~ (0.02 rad/s)^2, linear accel ~ (0.10 m/s^2)^2
    msg.angular_velocity_covariance = clamp_cov(
        msg.angular_velocity_covariance,
        [0.02**2,0,0, 0,0.02**2,0, 0,0,0.02**2]
    )
    msg.linear_acceleration_covariance = clamp_cov(
        msg.linear_acceleration_covariance,
        [0.10**2,0,0, 0,0.10**2,0, 0,0,0.10**2]
    )

    pub.publish(msg)

if __name__ == "__main__":
    rospy.init_node("imu_sanitize")
    in_topic  = rospy.get_param("~in",  "/imu/data")
    out_topic = rospy.get_param("~out", "/imu/data_fixed")
    imu_frame = rospy.get_param("~imu_frame", "imu_link")
    pub = rospy.Publisher(out_topic, Imu, queue_size=50)
    rospy.Subscriber(in_topic, Imu, lambda msg: cb(msg, imu_frame), queue_size=100)
    rospy.spin()
