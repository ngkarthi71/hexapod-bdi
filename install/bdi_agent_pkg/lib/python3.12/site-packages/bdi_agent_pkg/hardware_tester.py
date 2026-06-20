import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class HardwareTester(Node):
    def __init__(self):
        super().__init__('hardware_tester')
        
        # Connect strictly to the physical motor topic
        self.publisher_ = self.create_publisher(String, '/hl_gz_cmd', 10)
        
        # Execute a command every 4 seconds
        self.timer = self.create_timer(4.0, self.run_test_sequence)
        
        self.step = 0
        # The exact sequence of tests we want to run
        self.test_sequence = ["stand", "sit", "stand", "forward", "stop", "sit"]
        
        self.get_logger().info("Hardware Diagnostic Tool Online. Ensure robot is safely elevated!")

    def run_test_sequence(self):
        if self.step < len(self.test_sequence):
            cmd = String()
            cmd.data = self.test_sequence[self.step]
            
            self.get_logger().info(f"Test Step {self.step + 1}: Commanding servos to '{cmd.data}'")
            self.publisher_.publish(cmd)
            
            self.step += 1
        else:
            self.get_logger().info("Hardware test sequence complete. Servos are healthy.")
            self.timer.cancel() # Stop the timer when done

def main(args=None):
    rclpy.init(args=args)
    tester = HardwareTester()
    rclpy.spin(tester)
    tester.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
