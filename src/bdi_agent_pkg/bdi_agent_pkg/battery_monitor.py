#!/usr/bin/env python3

import sys
import os

import rclpy

from rclpy.node import Node

from std_msgs.msg import Float32


# =====================================================
# IMPORT FREENOVE ADC
# =====================================================

freenove_path = os.path.expanduser(
    '~/Freenove_Big_Hexapod_Robot_Kit_for_Raspberry_Pi/Code/Server'
)

sys.path.append(freenove_path)

os.chdir(freenove_path)

from adc import ADC


# =====================================================
# BATTERY MONITOR NODE
# =====================================================

class BatteryMonitor(Node):

    def __init__(self):

        super().__init__('battery_monitor')

        # -------------------------------------------------
        # ADC HARDWARE
        # -------------------------------------------------

        self.adc = ADC()

        # -------------------------------------------------
        # BATTERY PUBLISHER
        # -------------------------------------------------

        self.battery_pub = self.create_publisher(
            Float32,
            '/battery_voltage',
            10
        )

        # -------------------------------------------------
        # TIMER
        # -------------------------------------------------

        self.timer = self.create_timer(
            1.0,
            self.publish_battery
        )

        self.get_logger().info(
            'Battery Monitor Online.'
        )

    # =====================================================
    # READ + PUBLISH BATTERY
    # =====================================================

    def publish_battery(self):

        try:

            battery1, battery2 = (
                self.adc.read_battery_voltage()
            )

            battery_voltage = max(
                battery1,
                battery2
            )

            msg = Float32()

            msg.data = float(battery_voltage)

            self.battery_pub.publish(msg)

            self.get_logger().info(
                f'Battery Voltage: '
                f'{battery_voltage:.2f}V'
            )

        except Exception as e:

            self.get_logger().error(
                f'Battery read error: {e}'
            )


# =====================================================
# MAIN
# =====================================================

def main(args=None):

    rclpy.init(args=args)

    node = BatteryMonitor()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':

    main()