import rclpy
from rclpy.node import Node

from fan_interfaces.srv import SetFanSpeed


class FanSpeedClient(Node):
    """Sends one request to the /set_fan_speed service and prints the answer.

    Parameters:
        speed_percent (int): requested fan speed, 0-100 (default 50)
    """

    def __init__(self):
        super().__init__('fan_speed_client')
        self.declare_parameter('speed_percent', 50)
        self.client = self.create_client(SetFanSpeed, 'set_fan_speed')

    def send_request(self):
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for /set_fan_speed service...')
        request = SetFanSpeed.Request()
        request.speed_percent = self.get_parameter('speed_percent').value
        return self.client.call_async(request)


def main(args=None):
    rclpy.init(args=args)
    node = FanSpeedClient()
    future = node.send_request()
    rclpy.spin_until_future_complete(node, future)
    response = future.result()
    if response is not None:
        level = node.get_logger().info if response.success else node.get_logger().warn
        level(f'success={response.success}: {response.message}')
    else:
        node.get_logger().error('Service call failed')
    node.destroy_node()
    rclpy.shutdown()
