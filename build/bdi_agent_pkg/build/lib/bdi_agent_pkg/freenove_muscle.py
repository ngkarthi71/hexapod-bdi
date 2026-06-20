import sys
import os
import rclpy

from rclpy.node import Node
from std_msgs.msg import String

# ---------------------------------------------------
# FREENOVE PATH SETUP
# ---------------------------------------------------

freenove_path = os.path.expanduser(
    '~/Freenove_Big_Hexapod_Robot_Kit_for_Raspberry_Pi/Code/Server'
)

sys.path.append(freenove_path)
os.chdir(freenove_path)

import control


class FreenoveMuscleNode(Node):

    def __init__(self):

        super().__init__('freenove_muscle')

        self.subscription = self.create_subscription(
            String,
            '/hexapod_cmd',
            self.command_callback,
            10
        )

        self.get_logger().info(
            'Booting Freenove Kinematics Engine...'
        )

        self.robot = control.Control()

        self.get_logger().info(
            'Hexapod Muscle Node Online!'
        )

        # robot starts seated
        self.is_standing = False

    # ---------------------------------------------------
    # COMMAND CALLBACK
    # ---------------------------------------------------

    def command_callback(self, msg):

        command = msg.data.lower()

        self.get_logger().info(
            f'Received command: {command}'
        )

        try:

            # -------------------------------------------
            # STAND
            # -------------------------------------------

            if command == 'stand':

                self.robot.move_position(0, 0, 35)

                self.is_standing = True

            # -------------------------------------------
            # SIT
            # -------------------------------------------

            elif command == 'sit':

                self.robot.move_position(0, 0, -10)

                self.is_standing = False

            # -------------------------------------------
            # FORWARD
            # -------------------------------------------

            elif command == 'forward':

                if self.is_standing:

                    self.robot.run_gait([
                        'CMD_MOVE',
                        '1',
                        '0',
                        '20',
                        '8',
                        '0'
                    ])

            # -------------------------------------------
            # BACKWARD
            # -------------------------------------------

            elif command == 'backward':

                if self.is_standing:

                    self.robot.run_gait([
                        'CMD_MOVE',
                        '1',
                        '0',
                        '-20',
                        '8',
                        '0'
                    ])

            # -------------------------------------------
            # LEFT STRAFE
            # -------------------------------------------

            elif command == 'left':

                if self.is_standing:

                    self.robot.run_gait([
                        'CMD_MOVE',
                        '1',
                        '-20',
                        '0',
                        '8',
                        '0'
                    ])

            # -------------------------------------------
            # RIGHT STRAFE
            # -------------------------------------------

            elif command == 'right':

                if self.is_standing:

                    self.robot.run_gait([
                        'CMD_MOVE',
                        '1',
                        '20',
                        '0',
                        '8',
                        '0'
                    ])

            # -------------------------------------------
            # ROTATE LEFT 
            # -------------------------------------------

            elif command == 'rotate_left':

                if self.is_standing:

                    self.robot.run_gait([
                        'CMD_MOVE',
                        '1',
                        '0',
                        '0',
                        '8',
                        '15'
                    ])

            # -------------------------------------------
            # ROTATE RIGHT 
            # -------------------------------------------

            elif command == 'rotate_right':

                if self.is_standing:

                    self.robot.run_gait([
                        'CMD_MOVE',
                        '1',
                        '0',
                        '0',
                        '8',
                        '-15'
                    ])

            # -------------------------------------------
            # STOP
            # -------------------------------------------

            elif command == 'stop':

                self.robot.run_gait([
                    'CMD_MOVE',
                    '1',
                    '0',
                    '0',
                    '5',
                    '0'
                ])

        except Exception as e:

            self.get_logger().error(
                f'Error executing command: {e}'
            )


def main(args=None):

    rclpy.init(args=args)

    node = FreenoveMuscleNode()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':

    main()
