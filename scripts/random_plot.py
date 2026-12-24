import math
import random

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

DURATION = 40.0          # total run time in seconds
CENTER = 5.544445        # turtlesim window centre
SAFE_OUT = (1.5, 9.6)    # start steering back when outside this range
SAFE_IN = (2.5, 8.6)     # stop steering back when inside this range

# (name, linear.x range, angular.z range)
ACTIONS = [
    ("stop", (0.0, 0.0), (0.0, 0.0)),
    ("forward", (0.8, 2.0), (0.0, 0.0)),
    ("rotate", (0.0, 0.0), (-2.0, 2.0)),
    ("curve", (0.8, 1.8), (-2.0, 2.0)),
    ("stop", (0.0, 0.0), (0.0, 0.0)),
]


class RandomPlot(Node):
    def __init__(self):
        super().__init__('random_plot')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)
        self.pose = None
        self.avoiding = False
        self.lin = 0.0
        self.ang = 0.0
        self.t0 = self.get_clock().now()
        self.phase_end = 0.0
        self.done = False
        self.create_timer(0.1, self.tick)

    def on_pose(self, msg):
        self.pose = msg

    def now(self):
        return (self.get_clock().now() - self.t0).nanoseconds / 1e9

    def pick_action(self, t):
        name, lr, ar = random.choice(ACTIONS)
        self.lin = random.uniform(*lr)
        self.ang = random.uniform(*ar)
        dur = random.uniform(1.0, 3.0)
        self.phase_end = t + dur
        self.get_logger().info(
            f'{name}: linear={self.lin:.2f}, angular={self.ang:.2f}, for {dur:.1f}s')

    def steer_to_center(self):
        p = self.pose
        target = math.atan2(CENTER - p.y, CENTER - p.x)
        diff = math.atan2(math.sin(target - p.theta), math.cos(target - p.theta))
        ang = max(-2.0, min(2.0, 2.0 * diff))
        lin = 1.0 if abs(diff) < 0.5 else 0.0
        return lin, ang

    def tick(self):
        t = self.now()
        if t >= DURATION:
            self.pub.publish(Twist())
            self.get_logger().info('Done.')
            self.done = True
            return
        if self.pose is None:
            return  # wait for the first pose message

        p = self.pose
        outside = not (SAFE_OUT[0] < p.x < SAFE_OUT[1]
                       and SAFE_OUT[0] < p.y < SAFE_OUT[1])
        inside = (SAFE_IN[0] < p.x < SAFE_IN[1]
                  and SAFE_IN[0] < p.y < SAFE_IN[1])
        if outside and not self.avoiding:
            self.avoiding = True
            self.get_logger().info('near wall: steering back to the centre')
        elif inside and self.avoiding:
            self.avoiding = False
            self.phase_end = 0.0  # pick a new random action right away

        msg = Twist()
        if self.avoiding:
            msg.linear.x, msg.angular.z = self.steer_to_center()
        else:
            if t >= self.phase_end:
                self.pick_action(t)
            msg.linear.x = self.lin
            msg.angular.z = self.ang
        self.pub.publish(msg)


def main():
    rclpy.init()
    node = RandomPlot()
    try:
        while rclpy.ok() and not node.done:
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        node.pub.publish(Twist())
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
