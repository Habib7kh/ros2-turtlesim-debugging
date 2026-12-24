# 02 · Debugging a Running ROS 2 System with turtlesim

Using command-line tools and visualisation software to inspect and debug a live ROS 2 application. The system is `turtlesim` controlled by velocity commands.

## What was done
- Inspected nodes, topics, services and parameters with the `ros2` CLI.
- Measured the publication rate of `/turtle1/pose` with `ros2 topic hz` (about 61.8 Hz).
- Visualised the node graph with `rqt_graph` and plotted pose fields with `rqt_plot`.
- Changed `background_r` at runtime with `ros2 param set`, and used the `teleport_absolute` service.
- Diagnosed four failure scenarios: control node stopped, observer on the wrong topic, typo in topic name, stopped publisher.

## Important note on the keyboard
The keyboard teleop (`turtle_teleop_key`) did not receive key presses under WSL2 with Windows Terminal. The turtle was instead driven by the scripts in `scripts/`, which publish `geometry_msgs/msg/Twist` on the same topic `/turtle1/cmd_vel`. The report explains why this is equivalent for all the inspection tools, and states the one visible difference (the publisher node name).

## Files
| Path | Description |
|------|-------------|
| `scripts/random_loop.sh` | Random velocity commands from a shell loop |
| `scripts/random_turtle.py` | Random-walk publisher node (rclpy) |
| `scripts/random_plot.py` | Random walk that steers the turtle back from the walls |
| `scripts/timed_motions.sh` | Timed sequence: stop, forward, rotate, curve |
| `report/lab-report.pdf` | Full report with figures and the debugging table |

## Running it
```bash
source /opt/ros/jazzy/setup.bash
ros2 run turtlesim turtlesim_node            # terminal 1
python3 scripts/random_plot.py               # terminal 2
ros2 topic hz /turtle1/pose                  # terminal 3
ros2 run rqt_graph rqt_graph
```

## Key observation
A stopped turtle still publishes `/turtle1/pose` at the same rate, but the values stay constant and both velocities are zero. The command topic cannot show where the turtle is, which is why a separate state topic is needed when debugging.
