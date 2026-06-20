import sys
import time
import os

# IMPORTANT:
# point to Freenove server directory
SERVER_PATH = os.path.expanduser(
    "~/Freenove_Big_Hexapod_Robot_Kit_for_Raspberry_Pi/Code/Server"
)

sys.path.append(SERVER_PATH)
os.chdir(SERVER_PATH)

from control import Control

print("Starting robot...")

robot = Control()

# ---------------------------------------------------
# STAND
# ---------------------------------------------------

print("Standing...")
robot.move_position(0, 0, 35)

time.sleep(3)

# ---------------------------------------------------
# SIT
# ---------------------------------------------------

print("Sitting...")
robot.move_position(0, 0, -25)

time.sleep(3)

# ---------------------------------------------------
# STAND AGAIN
# ---------------------------------------------------

print("Standing again...")
robot.move_position(0, 0, 35)

time.sleep(2)

# ---------------------------------------------------
# MOVE FORWARD
# ---------------------------------------------------

print("Walking forward...")

for _ in range(8):

    robot.run_gait([
        'CMD_MOVE',
        '1',   # tripod gait
        '0',  # forward movement
        '20',   # no sideways
        '5',   # speed
        '0'    # no rotation
    ])

# ---------------------------------------------------
# SIT
# ---------------------------------------------------

print("Sitting Again...")
robot.move_position(0, 0, -25)

time.sleep(3)

# ---------------------------------------------------
# STOP
# ---------------------------------------------------

print("Stopping...")

robot.run_gait([
    'CMD_MOVE',
    '1',
    '0',
    '0',
    '5',
    '0'
])

time.sleep(2)

# ---------------------------------------------------
# RELAX SERVOS
# ---------------------------------------------------

print("Relaxing servos...")
robot.relax(True)

print("Done.")
