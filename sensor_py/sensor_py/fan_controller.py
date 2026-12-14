import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import Temperature


class FanController(Node):
    """Turns a simulated fan on when the temperature is above a threshold."""

    def __init__(self):
        super().__init__('fan_controller')
        self.threshold = 28.0
        self.fan_on = False
        self.subscription = self.create_subscription(
            Temperature, 'temperature', self.on_temperature, 10)
        self.get_logger().info(f'Fan controller started, threshold {self.threshold:.1f} °C')

    def on_temperature(self, msg):
        should_be_on = msg.temperature > self.threshold
        if should_be_on != self.fan_on:
            self.fan_on = should_be_on
            state = 'ON' if self.fan_on else 'OFF'
            self.get_logger().info(f'{msg.temperature:.2f} °C -> fan {state}')


def main(args=None):
    rclpy.init(args=args)
    node = FanController()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
