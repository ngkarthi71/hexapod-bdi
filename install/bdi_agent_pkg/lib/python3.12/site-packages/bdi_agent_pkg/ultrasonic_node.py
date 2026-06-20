#!/usr/bin/env python3

import sys
import os

import rclpy

from rclpy.node import Node
from std_msgs.msg import Float32

# ---------------------------------------------------
# IMPORT FREENOVE ULTRASONIC
# ---------------------------------------------------

freenove_path = os.path.expanduser(
    '~/Freenove_Big_Hexapod_Robot_Kit_for_Raspberry_Pi/Code/Server'
)

sys.path.append(freenove_path)

os.chdir(freenove_path)

from ultrasonic import Ultrasonic


class UltrasonicNode(Node):

    def __init__(self):

        super().__init__('ultrasonic_node')

        # -------------------------------------------
        # PUBLISHER
        # -------------------------------------------

        self.publisher = self.create_publisher(
            Float32,
            '/distance',
            10
        )

        # -------------------------------------------
        # SENSOR INIT
        # -------------------------------------------

        self.ultrasonic = Ultrasonic()

        self.get_logger().info(
            'Ultrasonic sensor online.'
        )

        # -------------------------------------------
        # TIMER
        # -------------------------------------------

        self.timer = self.create_timer(
            0.1,
            self.publish_distance
        )

    # ---------------------------------------------------

    def publish_distance(self):

        try:

            distance = self.ultrasonic.get_distance()

            if distance is not None:

                msg = Float32()

                msg.data = float(distance)

                self.publisher.publish(msg)

                self.get_logger().info(
                    f'Distance: {distance:.1f} cm'
                )

        except Exception as e:

            self.get_logger().error(
                f'Ultrasonic error: {e}'
            )

    # ---------------------------------------------------

    def destroy_node(self):

        self.ultrasonic.close()

        super().destroy_node()


def main(args=None):

    rclpy.init(args=args)

    node = UltrasonicNode()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':

    main()
