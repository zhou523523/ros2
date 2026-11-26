cmake_minimum_required(VERSION 3.8)
project(topic_pkg)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
# uncomment the following section in order to fill in
# further dependencies manually.
# find_package(<dependency> REQUIRED)
find_package(rclcpp REQUIRED)
find_package(std_msgs REQUIRED)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # comment the line when a copyright and license is added to all source files
  set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # comment the line when this package is in a git repo and when
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()
add_executable(publisher_node src/publisher_node.cpp)
ament_target_dependencies(publisher_node "rclcpp" "std_msgs")
# 给订阅者添加编译规则
add_executable(subscriber_node src/subscriber_node.cpp)
ament_target_dependencies(subscriber_node "rclcpp" "std_msgs")

# 给订阅者添加安装规则
install(TARGETS
  subscriber_node
  DESTINATION lib/${PROJECT_NAME})

install(TARGETS
  publisher_node
  DESTINATION lib/${PROJECT_NAME})

#话题发布者的类封装
add_executable(publisher_node_class src/publisher_node_class.cpp)
ament_target_dependencies(publisher_node_class "rclcpp" "std_msgs")

install(TARGETS
  publisher_node_class
  DESTINATION lib/${PROJECT_NAME})

#话题订阅者的类封装
add_executable(subscriber_node_class src/subscriber_node_class.cpp)
ament_target_dependencies(subscriber_node_class "rclcpp" "std_msgs")

install(TARGETS
  subscriber_node_class
  DESTINATION lib/${PROJECT_NAME})

  #launch文件夹的安装规则
  install(DIRECTORY launch
   DESTINATION share/${PROJECT_NAME}/
  )
ament_package()
