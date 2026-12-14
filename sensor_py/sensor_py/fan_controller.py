import rclpy
from rcl_interfaces.msg import SetParametersResult
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import Temperature


class FanController(Node):
    """Turns a simulated fan on when the temperature is above a threshold.

    Parameters:
        threshold (float): switch-on temperature in °C (default 28.0).
                           Can be changed at runtime with `ros2 param set`.
    """

    def __init__(self):
        super().__init__('fan_controller')
        self.declare_parameter('threshold', 28.0)
        self.threshold = self.get_parameter('threshold').value
        self.add_on_set_parameters_callback(self.on_parameters_changed)

        self.fan_on = False
        self.subscription = self.create_subscription(
            Temperature, 'temperature', self.on_temperature, 10)
        self.get_logger().info(f'Fan controller started, threshold {self.threshold:.1f} °C')

    def on_parameters_changed(self, params):
        for param in params:
            if param.name == 'threshold':
                if not isinstance(param.value, (int, float)):
                    return SetParametersResult(successful=False, reason='threshold must be a number')
                self.threshold = float(param.value)
                self.get_logger().info(f'Threshold changed to {self.threshold:.1f} °C')
        return SetParametersResult(successful=True)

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
