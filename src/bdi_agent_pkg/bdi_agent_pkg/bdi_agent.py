import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image       # For the camera topic
from std_msgs.msg import String     # For the movement topic

class BDIAgentNode(Node):
    def __init__(self):
        # Name this node 'bdi_agent' on the ROS 2 network
        super().__init__('bdi_agent')

        # 1. BELIEFS (Input): Subscribe to the camera topic
        self.camera_sub = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.camera_callback,
            10  # Queue size (how many messages to hold if we get behind)
        )
        
        # 2. INTENTIONS (Output): Publish to the movement topic
        self.movement_pub = self.create_publisher(
            String,
            '/hl_gz_cmd',
            10
        )

        # 3. THE BRAIN (Processing): Run a timer every 0.5 seconds
        timer_period = 0.5  
        self.timer = self.create_timer(timer_period, self.bdi_loop)

        # Internal state variables
        self.obstacle_detected = False
        self.get_logger().info("BDI Agent is online and ready!")

    def camera_callback(self, msg):
        # This function triggers automatically EVERY time a new frame arrives.
        # Here we will eventually process the image to update our "Beliefs".
        pass # Placeholder

    def bdi_loop(self):
        # This function runs twice a second. 
        # It evaluates Beliefs, prioritizes Desires, and executes Intentions.
        
        cmd = String() # 3. CHANGED: Create a blank String message
        
        if self.obstacle_detected:
            self.get_logger().info("U-Trap detected! Backing up...")
            cmd.data = "backward"  # Send text command
        else:
            self.get_logger().info("Path clear. Moving forward...")
            cmd.data = "forward"   # Send text command
        # Send the command to the hexapod's legs
        self.movement_pub.publish(cmd)

def main(args=None):
    # 1. Initialize the ROS 2 communication lines
    rclpy.init(args=args)
    
    # 2. Create an instance of our agent
    bdi_agent = BDIAgentNode()
    
    # 3. Keep the node alive and listening to topics indefinitely
    rclpy.spin(bdi_agent)
    
    # 4. Clean up and shut down when we press Ctrl+C
    bdi_agent.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()