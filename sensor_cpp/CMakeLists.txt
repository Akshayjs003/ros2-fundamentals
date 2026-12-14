cmake_minimum_required(VERSION 3.8)
project(sensor_cpp)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(fan_interfaces REQUIRED)

add_executable(temperature_publisher_cpp src/temperature_publisher.cpp)
ament_target_dependencies(temperature_publisher_cpp rclcpp sensor_msgs)

add_executable(fan_speed_server src/fan_speed_server.cpp)
ament_target_dependencies(fan_speed_server rclcpp fan_interfaces)

install(TARGETS
  temperature_publisher_cpp
  fan_speed_server
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
