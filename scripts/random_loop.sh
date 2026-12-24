#!/usr/bin/env bash
# Publishes random velocity commands to /turtle1/cmd_vel. Stop with Ctrl+C.
while true; do
  x=$(awk -v r=$RANDOM 'BEGIN{printf "%.2f", 0.5 + (r/32767)*2.0}')
  z=$(awk -v r=$RANDOM 'BEGIN{printf "%.2f", -2 + (r/32767)*4.0}')
  ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist \
    "{linear: {x: $x}, angular: {z: $z}}"
  sleep 0.3
done
