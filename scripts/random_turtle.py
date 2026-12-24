import random

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class RandomTurtle(Node):
    def __init__(self):
        super().__init__('random_turtle')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer = self.create_timer(1.0, self.move)

    def move(self):
        msg = Twist()
        msg.linear.x = random.uniform(0.5, 2.5)
        msg.angular.z = random.uniform(-2.0, 2.0)
        self.pub.publish(msg)
        self.get_logger().info(
            f'linear={msg.linear.x:.2f}, angular={msg.angular.z:.2f}')


def main():
    rclpy.init()
    node = RandomTurtle()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
