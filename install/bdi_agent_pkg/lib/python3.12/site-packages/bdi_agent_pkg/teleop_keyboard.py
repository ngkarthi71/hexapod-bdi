#!/usr/bin/env python3

import sys
import tty
import termios

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class HexapodTeleop(Node):

    def __init__(self):
        super().__init__('hexapod_teleop')

        self.publisher_ = self.create_publisher(
            String,
            '/hexapod_cmd',
            10
        )

        self.is_standing = False

        self.get_logger().info("Hexapod Keyboard Teleop Started")

        self.print_instructions()

        self.run()

    def print_instructions(self):

        print("""
===============================
 HEXAPOD TELEOP CONTROLS
===============================

Arrow Up    -> Forward
Arrow Down  -> Backward
Arrow Left  -> Strafe Left
Arrow Right -> Strafe Right

A           -> Rotate Left
D           -> Rotate right              

SPACE       -> Toggle Sit/Stand

q           -> Quit

===============================
""")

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
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

    def publish_command(self, command):

        msg = String()
        msg.data = command

        self.publisher_.publish(msg)

        self.get_logger().info(f"Command: {command}")

    def run(self):

        while rclpy.ok():

            key = self.get_key()

            # UP
            if key == '\x1b[A':
                self.publish_command('forward')

            # DOWN
            elif key == '\x1b[B':
                self.publish_command('backward')

            # RIGHT
            elif key == '\x1b[C':
                self.publish_command('right')

            # LEFT
            elif key == '\x1b[D':
                self.publish_command('left')

            # ROTATE RIGHT
            elif key == 'd':
                self.publish_command('rotate_right')

            # ROTATE LEFT
            elif key == 'a':
                self.publish_command('rotate_left')

            # SPACE
            elif key == ' ':

                if self.is_standing:
                    self.publish_command('sit')
                    self.is_standing = False
                else:
                    self.publish_command('stand')
                    self.is_standing = True

            # QUIT
            elif key == 'q':

                self.publish_command('stop')

                print("\nExiting teleop...")
                break


def main(args=None):

    rclpy.init(args=args)

    node = HexapodTeleop()

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()
