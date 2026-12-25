#!/usr/bin/env python3
import cv2
import rospy
from cv_bridge import CvBridge
from sensor_msgs.msg import Image


class Viewer:
    def __init__(self):
        self.bridge = CvBridge()
        self.image_sub = rospy.Subscriber(
            "/robot/camera1/image_raw_camera", Image, self.callback, queue_size=1
        )

    def callback(self, message):
        try:
            image = self.bridge.imgmsg_to_cv2(message, "bgr8")
            cv2.imshow("Camera", image)
            cv2.waitKey(1)
        except Exception as error:
            rospy.logerr_throttle(5.0, "Camera frame failed: %s", error)


def main():
    rospy.init_node("viewer_node")
    viewer = Viewer()
    rospy.spin()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
