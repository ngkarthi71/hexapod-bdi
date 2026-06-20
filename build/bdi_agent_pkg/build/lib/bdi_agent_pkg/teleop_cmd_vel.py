#!/usr/bin/env python3

import sys
import tty
import termios

import rclpy

from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import String

class TeleopCmdVel(Node):

    def __init__(self):

        super().__init__('teleop_cmd_vel')

        self.publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.behavior_pub = self.create_publisher(
            String,
            '/hexapod_behavior',
            10
        )

        self.linear_x = 0.0
        self.linear_y = 0.0
        self.angular_z = 0.0

        self.print_instructions()

        self.run()

    # ---------------------------------------------------

    def print_instructions(self):

        print("""

=============================
 HEXAPOD CONTINUOUS TELEOP
=============================

ARROWS:
↑ ↓ ← →

ROTATION:
a = rotate left
d = rotate right

SPACE:
stop

q:
quit

=============================

""")

    # ---------------------------------------------------

    def get_key(self):

        fd = sys.stdin.fileno()

        old_settings = termios.tcgetattr(fd)

        try:

            tty.setraw(sys.stdin.fileno())

            ch1 = sys.stdin.read(1)

            if ch1 == '\x1b':

                ch2 = sys.stdin.read(1)
                ch3 = sys.stdin.read(1)

                return ch1 + ch2 + ch3

            return ch1

        finally:

            termios.tcsetattr(
                fd,
                termios.TCSADRAIN,
                old_settings
            )

    # ---------------------------------------------------

    def publish_velocity(self):

        msg = Twist()

        msg.linear.x = self.linear_x
        msg.linear.y = self.linear_y
        msg.angular.z = self.angular_z

        self.publisher.publish(msg)

    # ---------------------------------------------------

    # ---------------------------------------------------

    def publish_behavior(self, behavior):

        msg = String()
        msg.data = behavior

        self.behavior_pub.publish(msg)
    
    # ---------------------------------------------------

    def run(self):

        while rclpy.ok():

            key = self.get_key()

            # FORWARD
            if key == '\x1b[A':

                self.linear_x = 1.0
                self.linear_y = 0.0
                self.angular_z = 0.0

            # BACKWARD
            elif key == '\x1b[B':

                self.linear_x = -1.0
                self.linear_y = 0.0
                self.angular_z = 0.0

            # RIGHT
            elif key == '\x1b[C':

                self.linear_x = 0.0
                self.linear_y = 1.0
                self.angular_z = 0.0

            # LEFT
            elif key == '\x1b[D':

                self.linear_x = 0.0
                self.linear_y = -1.0
                self.angular_z = 0.0

            # ROTATE LEFT
            elif key == 'a':

                self.linear_x = 0.0
                self.linear_y = 0.0
                self.angular_z = 1.0

            # ROTATE RIGHT
            elif key == 'd':

                self.linear_x = 0.0
                self.linear_y = 0.0
                self.angular_z = -1.0

            # WAVE
            elif key == 'w':

                self.publish_behavior('wave')

            # STOP
            elif key == ' ':

                self.linear_x = 0.0
                self.linear_y = 0.0
                self.angular_z = 0.0

            # QUIT
            elif key == 'q':

                break

            self.publish_velocity()


def main(args=None):

    rclpy.init(args=args)

    node = TeleopCmdVel()

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':

    main()
