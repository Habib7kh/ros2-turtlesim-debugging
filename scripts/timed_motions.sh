#!/usr/bin/env bash
# Timed sequence: stop, forward only, rotation only, curve.
ros2 service call /reset std_srvs/srv/Empty
echo ">>> 1. STOP"; sleep 4
echo ">>> 2. FORWARD ONLY"; timeout -s INT 8 ros2 topic pub -r 10 /turtle1/cmd_vel \
  geometry_msgs/msg/Twist "{linear: {x: 0.5}}" > /dev/null
echo ">>> 3. STOP"; sleep 4
echo ">>> 4. ROTATE ONLY"; timeout -s INT 8 ros2 topic pub -r 10 /turtle1/cmd_vel \
  geometry_msgs/msg/Twist "{angular: {z: 0.3}}" > /dev/null
echo ">>> 5. STOP"; sleep 4
echo ">>> 6. CURVE"; timeout -s INT 8 ros2 topic pub -r 10 /turtle1/cmd_vel \
  geometry_msgs/msg/Twist "{linear: {x: 0.5}, angular: {z: 0.4}}" > /dev/null
echo ">>> 7. STOP"; sleep 4
echo ">>> DONE"
