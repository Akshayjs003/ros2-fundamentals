# ROS 2 fundamentals (Jazzy)

Core ROS 2 concepts implemented in **Python (rclpy)** and **C++ (rclcpp)**, built around a small example: a simulated temperature sensor, a fan controller that reacts to it, and a service to set the fan speed.

![ROS 2](https://img.shields.io/badge/ROS%202-Jazzy-22314E?logo=ros&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-17-00599C?logo=cplusplus&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

## Concepts covered

- [x] Topics: publisher and subscriber (Python, and a C++ publisher)
- [x] Parameters, including changing a parameter while the node runs
- [x] Launch files with launch arguments
- [x] Custom service interface (`.srv`), C++ server and Python client
- [x] Building mixed Python / C++ workspaces with `colcon`

## Architecture

```mermaid
flowchart LR
    TP[temperature_publisher<br/>Python or C++] -- /temperature<br/>sensor_msgs/Temperature --> FC[fan_controller<br/>Python]
    CL[fan_speed_client<br/>Python] -- /set_fan_speed<br/>fan_interfaces/SetFanSpeed --> SV[fan_speed_server<br/>C++]
```

Node graph while the launch file is running:

![rqt_graph](docs/rqt_graph_day3.png)

## Packages

| Package | Language | Contents |
| --- | --- | --- |
| `sensor_py` | Python | `temperature_publisher`, `fan_controller`, `fan_speed_client`, launch file |
| `sensor_cpp` | C++ | `temperature_publisher_cpp`, `fan_speed_server` |
| `fan_interfaces` | IDL | `SetFanSpeed.srv` (request: `int32 speed_percent`; response: `bool success`, `string message`) |

### Nodes, topics and parameters

| Node | Publishes / serves | Subscribes / calls | Parameters |
| --- | --- | --- | --- |
| `temperature_publisher` | `/temperature` | | `period_s` (float, default 1.0) |
| `temperature_publisher_cpp` | `/temperature` | | |
| `fan_controller` | | `/temperature` | `threshold` (float °C, default 28.0, changeable at runtime) |
| `fan_speed_server` | service `/set_fan_speed` | | |
| `fan_speed_client` | | service `/set_fan_speed` | `speed_percent` (int, default 50) |

## Build

Tested on Ubuntu 24.04 with ROS 2 Jazzy.

```bash
mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
git clone https://github.com/Akshayjs003/ros2-fundamentals.git
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build
source install/setup.bash
```

## Run

**Sensor and fan controller with one command** (launch file with arguments):

```bash
ros2 launch sensor_py sensor_demo.launch.py threshold:=27.0
```

**Change the threshold while it runs** (second terminal):

```bash
ros2 param set /fan_controller threshold 26.0
```

**C++ publisher instead of the Python one:**

```bash
ros2 run sensor_cpp temperature_publisher_cpp
```

**Service: C++ server and Python client:**

```bash
ros2 run sensor_cpp fan_speed_server
ros2 run sensor_py fan_speed_client --ros-args -p speed_percent:=60   # second terminal
```

Or call the service from the command line:

```bash
ros2 service call /set_fan_speed fan_interfaces/srv/SetFanSpeed "{speed_percent: 120}"
```

(returns `success: false` because the value is outside 0–100)

## Useful commands

```bash
ros2 topic echo /temperature
ros2 topic hz /temperature
ros2 node list
ros2 param list /fan_controller
rqt_graph
```

## Repository structure

```
ros2-fundamentals/
├── fan_interfaces/        # custom service definition
│   └── srv/SetFanSpeed.srv
├── sensor_cpp/            # C++ nodes
│   └── src/
├── sensor_py/             # Python nodes and launch file
│   ├── launch/sensor_demo.launch.py
│   └── sensor_py/
└── docs/                  # images
```

## References

- [ROS 2 Jazzy tutorials](https://docs.ros.org/en/jazzy/Tutorials.html)
