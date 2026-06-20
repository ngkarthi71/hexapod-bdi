#!/usr/bin/env python3

import sys
import os

import rclpy

from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import String
from std_msgs.msg import Float32

# ---------------------------------------------------
# FREENOVE IMPORT
# ---------------------------------------------------

freenove_path = os.path.expanduser(
    '~/Freenove_Big_Hexapod_Robot_Kit_for_Raspberry_Pi/Code/Server'
)

sys.path.append(freenove_path)

os.chdir(freenove_path)

import control
from adc import ADC
from ultrasonic import Ultrasonic


class MotionController(Node):

    def __init__(self):

        super().__init__('motion_controller')

        # -------------------------------------------
        # SUBSCRIBE TO VELOCITY COMMANDS
        # -------------------------------------------

        self.subscription = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.cmd_vel_callback,
            10
        )

        # -------------------------------------------
        # SUBSCRIBE TO BEHAVIOR COMMANDS
        # -------------------------------------------

        self.behavior_sub = self.create_subscription(
            String,
            'hexapod_behavior',
            self.behavior_callback,
            10
        )


        # -------------------------------------------
        # INIT ROBOT
        # -------------------------------------------

        self.get_logger().info(
            'Starting Freenove Motion Controller...'
        )

        self.robot = control.Control()

        self.robot.move_position(0, 0, 45)

        self.get_logger().info(
            'Robot standing.'
        )

        # -------------------------------------------
        # CURRENT VELOCITIES
        # -------------------------------------------

        self.linear_x = 0.0
        self.linear_y = 0.0
        self.angular_z = 0.0

        # -------------------------------------------
        # STABILIZATION
        # -------------------------------------------

        self.stabilization_enabled = True

        self.roll_gain = 0.6
        self.pitch_gain = 0.6

        # -------------------------------------------
        # CONTROL LOOP TIMER
        # 10Hz = every 0.1 sec
        # -------------------------------------------

        self.timer = self.create_timer(
            0.1,
            self.control_loop
        )

        self.is_waving = False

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

        self.get_logger().info(
            'Battery Monitor Online.'
        )

        # -------------------------------------------
        # ULTRASONIC PUBLISHER
        # -------------------------------------------

        self.ultrasonic_pub = self.create_publisher(
            Float32,
            '/distance',
            10
        )

        # -------------------------------------------
        # SENSOR INIT
        # -------------------------------------------

        self.ultrasonic = Ultrasonic()


    # ---------------------------------------------------
    # RECEIVE VELOCITY COMMANDS
    # ---------------------------------------------------

    def cmd_vel_callback(self, msg):

        self.linear_x = msg.linear.x
        self.linear_y = msg.linear.y
        self.angular_z = msg.angular.z

    # ---------------------------------------------------
    # RECEIVE BEHAVIOR COMMANDS
    # ---------------------------------------------------

    def behavior_callback(self, msg):

        behavior = msg.data

        self.get_logger().info(
            f'Behavior Command: {behavior}'
        )

        if behavior == 'wave':

            self.wave_motion()

    # ---------------------------------------------------
    # MAIN CONTROL LOOP
    # ---------------------------------------------------

    def control_loop(self):

        self.publish_battery()
        self.publish_distance()

        # Convert ROS velocities to gait values

        x = int(self.linear_y * 10)
        y = int(self.linear_x * 10)
        rotation = int(self.angular_z * 15)

        speed = 8

        roll = 0
        pitch = 0

        try:

            roll, pitch, yaw = self.robot.imu.update_imu_state()

        except:
            self.get_logger().warn(
                f'IMU read failed: {e}'
            )

        if self.stabilization_enabled:
            corrected_roll = -roll * self.roll_gain
            corrected_pitch = -pitch * self.pitch_gain

            points = self.robot.calculate_posture_balance(
                corrected_roll,
                corrected_pitch,
                0
            )

            self.robot.transform_coordinates(points)

        try:

            self.robot.run_gait([
                'CMD_MOVE',
                '1',
                str(x),
                str(y),
                str(speed),
                str(rotation)
            ])

        except Exception as e:

            self.get_logger().error(
                f'Control loop error: {e}'
            )

    # ---------------------------------------------------
    # WAVE MOTION
    # ---------------------------------------------------

    def wave_motion(self):

        if self.is_waving:
            return

        self.is_waving = True

        try:

            self.get_logger().info(
                'Starting wave gesture..'
            )

            # -----------------------------------------
            # FRONT LEFT LEG
            # -----------------------------------------

            COXA = 15
            FEMUR = 14
            TIBIA = 13

            # -----------------------------------------
            # LIFT LEG
            # -----------------------------------------

            self.robot.servo.set_servo_angle(FEMUR, 40)
            self.robot.servo.set_servo_angle(TIBIA, 140)
            
            import time

            time.sleep(1)

            # -----------------------------------------
            # WAVE
            # -----------------------------------------

            for _ in range(3):

                self.robot.servo.set_servo_angle(COXA, 60)
                time.sleep(0.4)
                self.robot.servo.set_servo_angle(COXA, 120)
                time.sleep(0.4)

            # -----------------------------------------
            # CENTER LEG
            # -----------------------------------------

            self.robot.servo.set_servo_angle(COXA, 90)
            time.sleep(0.5)

            # -----------------------------------------
            # LOWER LEG
            # -----------------------------------------

            self.robot.servo.set_servo_angle(FEMUR, 10)
            self.robot.servo.set_servo_angle(TIBIA, 170)

            time.sleep(1)

            self.get_logger().info(
                'Wave completed..'
            )

        except Exception as e:
            self.get_logger().info(
                f'Wave error: {e}'
            )

        self.is_waving = False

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

    # ---------------------------------------------------

    def publish_distance(self):

        try:

            distance = self.ultrasonic.get_distance()

            if distance is not None:

                msg = Float32()

                msg.data = float(distance)

                self.ultrasonic_pub.publish(msg)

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

    node = MotionController()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':

    main()
