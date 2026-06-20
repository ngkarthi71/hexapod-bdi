#!/usr/bin/env python3

import time

import rclpy

from rclpy.node import Node

from std_msgs.msg import String

from enum import Enum


# =====================================================
# ROBOT STATES
# =====================================================

class RobotState(Enum):

    IDLE = 0

    EXPLORE = 1

    AVOID = 2

    SOCIAL = 3


# =====================================================
# SIMULATION FSM AGENT
# =====================================================

class SimulationReactiveAgent(Node):

    def __init__(self):

        super().__init__(
            'simulation_reactive_agent'
        )

        # -------------------------------------------------
        # GAZEBO COMMAND PUBLISHER
        # -------------------------------------------------

        self.cmd_pub = self.create_publisher(
            String,
            '/hl_gz_cmd',
            10
        )

        # -------------------------------------------------
        # FSM STATE
        # -------------------------------------------------

        self.state = RobotState.EXPLORE

        self.state_start_time = time.time()

        # -------------------------------------------------
        # TIMING
        # -------------------------------------------------

        self.forward_duration = 6.0

        self.turn_duration = 2.5

        self.social_duration = 4.0

        # -------------------------------------------------
        # MAIN LOOP
        # -------------------------------------------------

        self.timer = self.create_timer(
            0.2,
            self.control_loop
        )

        self.get_logger().info(
            'Simulation FSM Agent Online.'
        )

    # =====================================================
    # STATE TRANSITIONS
    # =====================================================

    def transition_to(self, new_state):

        self.get_logger().info(
            f'{self.state.name} -> '
            f'{new_state.name}'
        )

        self.state = new_state

        self.state_start_time = time.time()

    # =====================================================
    # SEND GAZEBO COMMAND
    # =====================================================

    def send_command(self, command):

        msg = String()

        msg.data = command

        self.cmd_pub.publish(msg)

        self.get_logger().info(
            f'Sent command: {command}'
        )

    # =====================================================
    # MAIN FSM LOOP
    # =====================================================

    def control_loop(self):

        elapsed = (
            time.time() - self.state_start_time
        )

        # =================================================
        # EXPLORE
        # =================================================

        if self.state == RobotState.EXPLORE:

            self.send_command('forward')

            if elapsed > self.forward_duration:

                self.transition_to(
                    RobotState.AVOID
                )

        # =================================================
        # AVOID
        # =================================================

        elif self.state == RobotState.AVOID:

            self.send_command(
                'turn_left'
            )

            if elapsed > self.turn_duration:

                self.transition_to(
                    RobotState.SOCIAL
                )

        # =================================================
        # SOCIAL
        # =================================================

        elif self.state == RobotState.SOCIAL:

            self.send_command('rock')

            if elapsed > self.social_duration:

                self.send_command(
                    'al_pelo'
                )

                self.transition_to(
                    RobotState.EXPLORE
                )

        # =================================================
        # IDLE
        # =================================================

        elif self.state == RobotState.IDLE:

            self.send_command('stop')


# =====================================================
# MAIN
# =====================================================

def main(args=None):

    rclpy.init(args=args)

    node = SimulationReactiveAgent()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':

    main()
