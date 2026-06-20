#!/usr/bin/env python3

import time

import rclpy

from rclpy.node import Node

from std_msgs.msg import Float32
from std_msgs.msg import String

from geometry_msgs.msg import Twist

from enum import Enum

from std_msgs.msg import Float32


# =====================================================
# ROBOT STATES
# =====================================================

class RobotState(Enum):

    IDLE = 0

    EXPLORE = 1

    AVOID = 2

    RECOVER = 3

    WAVE = 4


# =====================================================
# REACTIVE AGENT
# =====================================================

class ReactiveAgent(Node):

    def __init__(self):

        super().__init__('reactive_agent')

        # -------------------------------------------------
        # SUBSCRIBE TO DISTANCE SENSOR
        # -------------------------------------------------

        self.distance_sub = self.create_subscription(
            Float32,
            '/distance',
            self.distance_callback,
            10
        )

        # -------------------------------------------------
        # SUBSCRIBE TO EXTERNAL WAVE REQUESTS
        # -------------------------------------------------

        self.wave_request_sub = self.create_subscription(
            String,
            '/wave_request',
            self.wave_request_callback,
            10
        )

        # -------------------------------------------------
        # SUBSCRIBE TO BATTERY SENSOR
        # -------------------------------------------------

        self.battery_sub = self.create_subscription(
            Float32,
            '/battery_voltage',
            self.battery_callback,
            10
        )

        # -------------------------------------------------
        # PUBLISH LOCOMOTION COMMANDS
        # -------------------------------------------------

        self.cmd_pub = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        # -------------------------------------------------
        # PUBLISH HIGH-LEVEL BEHAVIORS
        # -------------------------------------------------

        self.behavior_pub = self.create_publisher(
            String,
            '/hexapod_behavior',
            10
        )

        # -------------------------------------------------
        # FSM STATE
        # -------------------------------------------------

        self.state = RobotState.EXPLORE

        self.state_start_time = time.time()

        # -------------------------------------------------
        # SENSOR DATA
        # -------------------------------------------------

        self.current_distance = None

        self.obstacle_threshold = 40.0

        self.obstacle_counter = 0

        self.ignore_obstacle_until = 0

        # -------------------------------------------------
        # VOLTAGE DATA
        # -------------------------------------------------

        self.MIN_VOLTAGE = 6.4

        self.MAX_VOLTAGE = 8.4

        self.threshold_voltage = 6.8

        # -------------------------------------------------
        # BELIEF SYSTEM
        # -------------------------------------------------

        self.beliefs = {

            "ObstacleAhead": False,

            "IsExploring": True,

            "IsRecovering": False,

            "IsSocializing": False,

            "LastTurnDirection": "LEFT",

            "BatteryVoltage": 8.4,

            "BatteryPercent": 100.0,

            "BatteryLow": False,
        }

        # -------------------------------------------------
        # INTERNAL FLAGS
        # -------------------------------------------------

        self.wave_sent = False

        # -------------------------------------------------
        # TIMING
        # -------------------------------------------------

        self.avoid_duration = 0.8

        self.recover_duration = 1.0

        self.wave_duration = 5.0

        # -------------------------------------------------
        # MAIN CONTROL LOOP
        # -------------------------------------------------

        self.timer = self.create_timer(
            0.2,
            self.control_loop
        )

        self.get_logger().info(
            'Reactive FSM Agent Online.'
        )

    # =====================================================
    # STATE TRANSITIONS
    # =====================================================

    def transition_to(self, new_state):

        self.get_logger().info(
            f'{self.state.name} -> {new_state.name}'
        )

        self.state = new_state

        self.state_start_time = time.time()

        # -------------------------------------------------
        # UPDATE BELIEFS
        # -------------------------------------------------

        self.beliefs["IsExploring"] = (
            new_state == RobotState.EXPLORE
        )

        self.beliefs["IsRecovering"] = (
            new_state == RobotState.RECOVER
        )

        self.beliefs["IsSocializing"] = (
            new_state == RobotState.WAVE
        )

    # =====================================================
    # SENSOR CALLBACKS
    # =====================================================

    def distance_callback(self, msg):

        self.current_distance = msg.data

    # =====================================================
    # WAVE REQUEST CALLBACK
    # =====================================================

    def wave_request_callback(self, msg):

        if msg.data == 'wave':

            # Only allow wave in safe states
            if self.beliefs["IsExploring"]:

                self.transition_to(
                    RobotState.WAVE
                )

    # =====================================================
    # BATTERY CALLBACK
    # =====================================================

    def battery_callback(self, msg):

        voltage = msg.data

        self.beliefs["BatteryVoltage"] = (
            voltage
        )

        # ---------------------------------------------
        # VOLTAGE → PERCENT
        # ---------------------------------------------

        battery_percent = (
            (
                voltage - 6.4
            )
            /
            (
                8.4 - 6.4
            )
        ) * 100

        battery_percent = max(
            0,
            min(100, battery_percent)
        )

        self.beliefs["BatteryPercent"] = (
            round(battery_percent, 1)
        )

        # ---------------------------------------------
        # LOW BATTERY BELIEF
        # ---------------------------------------------

        self.beliefs["BatteryLow"] = (
            voltage < self.threshold_voltage
        )

    # =====================================================
    # BELIEF UPDATE SYSTEM
    # =====================================================

    def update_beliefs(self):

        # -------------------------------------------------
        # OBSTACLE BELIEF
        # -------------------------------------------------

        self.beliefs["ObstacleAhead"] = (
            self.current_distance
            < self.obstacle_threshold
        )

    # =====================================================
    # DEBUG BELIEF PRINTING
    # =====================================================

    def print_beliefs(self):

        self.get_logger().info(
            f'Beliefs: {self.beliefs}'
        )

    # =====================================================
    # MAIN FSM LOOP
    # ==========================================self.obstacle_counter = 0===========

    def control_loop(self):

        # -------------------------------------------------
        # UPDATE BELIEFS
        # -------------------------------------------------

        self.update_beliefs()

        # -------------------------------------------------
        # DEBUG BELIEFS EVERY 5 SECONDS
        # -------------------------------------------------

        if int(time.time()) % 5 == 0:

            self.print_beliefs()

        msg = Twist()

        # =================================================
        # OBSTACLE DETECTION
        # =================================================

        current_time = time.time()

        sensor_allowed = (
            current_time >
            self.ignore_obstacle_until
        )

        if (
            sensor_allowed
            and
            self.beliefs["IsExploring"]
            and
            self.beliefs["ObstacleAhead"]
        ):

            self.get_logger().info(
                f'Obstacle detected at '
                f'{self.current_distance:.1f} cm'
            )

            # ---------------------------------------------
            # TEMPORARILY IGNORE SENSOR
            # ---------------------------------------------

            self.ignore_obstacle_until = (
                time.time() + 1.5
            )

            # ---------------------------------------------
            # ALTERNATE TURN DIRECTION
            # ---------------------------------------------

            if self.beliefs["LastTurnDirection"] == "LEFT":

                self.beliefs["LastTurnDirection"] = "RIGHT"

            else:

                self.beliefs["LastTurnDirection"] = "LEFT"

            # ---------------------------------------------
            # ENTER AVOID STATE
            # ---------------------------------------------

            self.transition_to(
                RobotState.AVOID
            )
        # =================================================
        # EXPLORE STATE
        # =================================================

        if self.beliefs["IsExploring"]:

            msg.linear.x = 1.0

            msg.linear.y = 0.0

            msg.angular.z = 0.0

        # =================================================
        # AVOID STATE
        # =================================================

        elif self.state == RobotState.AVOID:

            msg.linear.x = 0.0

            msg.linear.y = 0.0

            # Alternate turn direction
            if self.beliefs["LastTurnDirection"] == "LEFT":

                msg.angular.z = 0.4

            else:

                msg.angular.z = -0.4

            elapsed = (
                time.time() - self.state_start_time
            )

            if elapsed > self.avoid_duration:

                self.transition_to(
                    RobotState.RECOVER
                )

        # =================================================
        # RECOVER STATE
        # =================================================

        elif self.beliefs["IsRecovering"]:

            msg.linear.x = 0.0

            msg.linear.y = 0.0

            msg.angular.z = 0.0

            elapsed = (
                time.time() - self.state_start_time
            )

            if elapsed > self.recover_duration:

                self.transition_to(
                    RobotState.EXPLORE
                )

        # =================================================
        # WAVE STATE
        # =================================================

        elif self.beliefs["IsSocializing"]:

            # Stop locomotion
            msg.linear.x = 0.0

            msg.linear.y = 0.0

            msg.angular.z = 0.0

            # Send wave command ONCE
            if not self.wave_sent:

                self.get_logger().info(
                    'Sending wave behavior.'
                )

                behavior_msg = String()

                behavior_msg.data = 'wave'

                self.behavior_pub.publish(
                    behavior_msg
                )

                self.wave_sent = True

            elapsed = (
                time.time() - self.state_start_time
            )

            # Wait until gesture complete
            if elapsed > self.wave_duration:

                self.wave_sent = False

                self.transition_to(
                    RobotState.RECOVER
                )

        # -------------------------------------------------
        # LOW BATTERY SAFETY
        # -------------------------------------------------

        if self.beliefs["BatteryLow"]:

            self.get_logger().warn(
                f'LOW BATTERY: '
                f'{self.beliefs["BatteryVoltage"]:.2f}V'
            )

            self.transition_to(
                RobotState.IDLE
            )

        # =================================================
        # IDLE STATE
        # =================================================

        elif self.state == RobotState.IDLE:

            msg.linear.x = 0.0

            msg.linear.y = 0.0

            msg.angular.z = 0.0

        # -------------------------------------------------
        # PUBLISH MOTION COMMAND
        # -------------------------------------------------

        self.cmd_pub.publish(msg)


# =====================================================
# MAIN
# =====================================================

def main(args=None):

    rclpy.init(args=args)

    node = ReactiveAgent()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':

    main()