#!/usr/bin/env python3
"""Qt panel for sending named navigation goals to move_base."""
import sys
import threading

import actionlib
import rospy
from actionlib_msgs.msg import GoalStatusArray
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal
from nav_msgs.msg import Odometry
from PyQt5 import QtCore, QtWidgets

import ui1


class MainWindow(QtWidgets.QMainWindow, ui1.Ui_MainWindow):
    position_updated = QtCore.pyqtSignal(float, float)
    status_updated = QtCore.pyqtSignal(str)

    def __init__(self):
        super(MainWindow, self).__init__()
        self.setupUi(self)
        self.position_updated.connect(self.show_position)
        self.status_updated.connect(self.label.setText)
        self._buttons = [getattr(self, "Button{}".format(i)) for i in range(1, 17)]
        for button in self._buttons:
            button.clicked.connect(lambda checked=False, b=button: self.send_button_goal(b))
        self.substatus = rospy.Subscriber("/move_base/status", GoalStatusArray, self.status_callback, queue_size=10)
        self.odomstatus = rospy.Subscriber("/odom", Odometry, self.odom_callback, queue_size=10)
        self.label.setText("Ожидание навигации")

    def send_button_goal(self, button):
        try:
            goal = (
                float(button.property("CoordX")),
                float(button.property("CoordY")),
                float(button.property("CoordZ")),
                float(button.property("CoordW")),
            )
        except (TypeError, ValueError) as error:
            self.status_updated.emit("Некорректная цель: {}".format(error))
            return
        threading.Thread(target=self.send_goal, args=goal, daemon=True).start()

    def send_goal(self, x, y, z, w):
        try:
            client = actionlib.SimpleActionClient("move_base", MoveBaseAction)
            if not client.wait_for_server(rospy.Duration(5.0)):
                self.status_updated.emit("move_base недоступен")
                return
            goal = MoveBaseGoal()
            goal.target_pose.header.frame_id = "map"
            goal.target_pose.header.stamp = rospy.Time.now()
            goal.target_pose.pose.position.x = x
            goal.target_pose.pose.position.y = y
            goal.target_pose.pose.orientation.z = z
            goal.target_pose.pose.orientation.w = w
            client.send_goal(goal)
            self.status_updated.emit("Цель отправлена")
        except Exception as error:
            rospy.logerr("Не удалось отправить цель: %s", error)
            self.status_updated.emit("Ошибка отправки цели")

    def odom_callback(self, message):
        self.position_updated.emit(message.pose.pose.position.x, message.pose.pose.position.y)

    @QtCore.pyqtSlot(float, float)
    def show_position(self, x, y):
        self.label_5.setText("{:.2f}".format(x))
        self.label_6.setText("{:.2f}".format(y))

    def status_callback(self, message):
        if not message.status_list:
            return
        status = message.status_list[-1].status
        labels = {
            0: "Цель ожидает",
            1: "Робот движется к цели",
            2: "Цель отменяется",
            3: "Цель достигнута",
            4: "Не удалось построить маршрут",
            5: "Цель отклонена",
            8: "Цель отменена",
            9: "Потеряна связь с целью",
        }
        self.status_updated.emit(labels.get(status, "Статус навигации: {}".format(status)))


def main():
    rospy.init_node("goal_panel")
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec_()


if __name__ == "__main__":
    main()
