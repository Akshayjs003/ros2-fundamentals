// Simulated temperature sensor in C++ (rclcpp).
// Publishes sensor_msgs/Temperature on /temperature once per second.

#include <chrono>
#include <cmath>
#include <memory>
#include <random>

#include "rclcpp/rclcpp.hpp"
#include "sensor_msgs/msg/temperature.hpp"

using namespace std::chrono_literals;

class TemperaturePublisher : public rclcpp::Node
{
public:
  TemperaturePublisher()
  : Node("temperature_publisher_cpp"), noise_(-0.3, 0.3)
  {
    publisher_ = create_publisher<sensor_msgs::msg::Temperature>("temperature", 10);
    timer_ = create_wall_timer(1s, std::bind(&TemperaturePublisher::publish_temperature, this));
  }

private:
  void publish_temperature()
  {
    sensor_msgs::msg::Temperature msg;
    msg.header.stamp = now();
    msg.header.frame_id = "sensor_link";
    // Slow sine wave around 25 degC plus a little noise, like a real sensor
    msg.temperature = 25.0 + 5.0 * std::sin(t_ / 10.0) + noise_(rng_);
    msg.variance = 0.09;
    publisher_->publish(msg);
    RCLCPP_INFO(get_logger(), "Temperature: %.2f C", msg.temperature);
    t_ += 1.0;
  }

  rclcpp::Publisher<sensor_msgs::msg::Temperature>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;
  double t_{0.0};
  std::mt19937 rng_{std::random_device{}()};
  std::uniform_real_distribution<double> noise_;
};

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<TemperaturePublisher>());
  rclcpp::shutdown();
  return 0;
}
