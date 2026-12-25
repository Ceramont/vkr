#!/usr/bin/env python3
"""Build a LaserScan from the robot's eight Gazebo range sensors."""
import math
import threading

import rospy
from sensor_msgs.msg import LaserScan, Range

SENSOR_COUNT = 8
_sensor_ranges = [float("inf")] * SENSOR_COUNT
_sensor_lock = threading.Lock()


def range_callback(index, message):
    value = message.range
    if not math.isfinite(value) or value < message.min_range or value > message.max_range:
        value = float("inf")
    with _sensor_lock:
        _sensor_ranges[index] = value


def publish_scan():
    publisher = rospy.Publisher("/scan", LaserScan, queue_size=10)
    rate = rospy.Rate(20)
    increment = 2.0 * math.pi / SENSOR_COUNT
    while not rospy.is_shutdown():
        with _sensor_lock:
            ranges = list(_sensor_ranges)
        scan = LaserScan()
        scan.header.stamp = rospy.Time.now()
        scan.header.frame_id = "ultra_Link"
        scan.angle_min = 0.0
        scan.angle_increment = increment
        scan.angle_max = (SENSOR_COUNT - 1) * increment
        scan.range_min = 0.05
        scan.range_max = 7.0
        scan.ranges = ranges
        publisher.publish(scan)
        rate.sleep()


def main():
    rospy.init_node("range_to_scan")
    for index in range(SENSOR_COUNT):
        rospy.Subscriber(
            "/sensor/ir_{}".format(index + 1),
            Range,
            lambda message, i=index: range_callback(i, message),
            queue_size=10,
        )
    publish_scan()


if __name__ == "__main__":
    main()
