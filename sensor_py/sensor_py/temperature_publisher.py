import math
import random

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import Temperature


class TemperaturePublisher(Node):
    """Simulates a temperature sensor and publishes readings on /temperature.

    Parameters:
        period_s (float): time between readings in seconds (default 1.0)
    """

    def __init__(self):
        super().__init__('temperature_publisher')
        self.declare_parameter('period_s', 1.0)
        period = self.get_parameter('period_s').value

        self.publisher_ = self.create_publisher(Temperature, 'temperature', 10)
        self.timer = self.create_timer(period, self.publish_temperature)
        self.t = 0.0

    def publish_temperature(self):
        msg = Temperature()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'sensor_link'
        # Slow sine wave around 25 °C plus a little noise, like a real sensor
        msg.temperature = 25.0 + 5.0 * math.sin(self.t / 10.0) + random.uniform(-0.3, 0.3)
        msg.variance = 0.09
        self.publisher_.publish(msg)
        self.get_logger().info(f'Temperature: {msg.temperature:.2f} °C')
        self.t += 1.0


def main(args=None):
    rclpy.init(args=args)
    node = TemperaturePublisher()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
