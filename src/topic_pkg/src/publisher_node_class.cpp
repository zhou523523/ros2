#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"
#include <chrono>

class MyPublisher : public rclcpp::Node
{
public:
    MyPublisher() : Node("publisher_node_class")
    {
        publisher_ = this->create_publisher<std_msgs::msg::String>("/my_topic", 10);

        timer_ = this->create_wall_timer(
            std::chrono::milliseconds(1000),
            std::bind(&MyPublisher::timer_callback, this)
        );

        RCLCPP_INFO(this->get_logger(), "类封装的发布者已启动！");
    }

private:
    void timer_callback()
    {
        auto message = std_msgs::msg::String();
        message.data = "Hello World (from class)!";

        publisher_->publish(message);
    }

    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
    rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);

    auto node = std::make_shared<MyPublisher>();

    rclcpp::spin(node);

    rclcpp::shutdown();
    return 0;
}