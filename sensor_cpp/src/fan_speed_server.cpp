// Service server in C++: accepts a fan speed (0-100 %) on /set_fan_speed.

#include <functional>
#include <memory>
#include <string>

#include "rclcpp/rclcpp.hpp"
#include "fan_interfaces/srv/set_fan_speed.hpp"

using SetFanSpeed = fan_interfaces::srv::SetFanSpeed;

class FanSpeedServer : public rclcpp::Node
{
public:
  FanSpeedServer()
  : Node("fan_speed_server")
  {
    service_ = create_service<SetFanSpeed>(
      "set_fan_speed",
      std::bind(&FanSpeedServer::handle_request, this, std::placeholders::_1, std::placeholders::_2));
    RCLCPP_INFO(get_logger(), "Service /set_fan_speed is ready");
  }

private:
  void handle_request(
    const std::shared_ptr<SetFanSpeed::Request> request,
    std::shared_ptr<SetFanSpeed::Response> response)
  {
    if (request->speed_percent < 0 || request->speed_percent > 100) {
      response->success = false;
      response->message = "speed_percent must be between 0 and 100, got " +
        std::to_string(request->speed_percent);
    } else {
      speed_percent_ = request->speed_percent;
      response->success = true;
      response->message = "Fan speed set to " + std::to_string(speed_percent_) + " %";
    }
    RCLCPP_INFO(get_logger(), "%s", response->message.c_str());
  }

  rclcpp::Service<SetFanSpeed>::SharedPtr service_;
  int32_t speed_percent_{0};
};

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<FanSpeedServer>());
  rclcpp::shutdown();
  return 0;
}
