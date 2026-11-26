from launch_ros.actions import Node
from launch import LaunchDescription

def generate_launch_description():
    publisher_node = Node(
        package='topic_pkg',
        executable='publisher_node_class',
        name='my_publisher',
        output='screen'
    )

    subscriber_node = Node(
        package='topic_pkg',
        executable='subscriber_node_class',
        name='subscriber_node_class',
        output='screen'
    )

    ld = LaunchDescription()

    ld.add_action(publisher_node)
    ld.add_action(subscriber_node)

    return ld