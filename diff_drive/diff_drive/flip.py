"""Flip node code."""
from geometry_msgs.msg import TransformStamped, Twist, Vector3

from nav_msgs.msg import Odometry

import rclpy
from rclpy.node import Node

import tf2_ros


class Flip(Node):
    """
    Flip Node.

    PUBLISHES
    ---------
    cmd_vel (geometry_msgs/msg/Twsit) - control inputs to the turtle

    SUBSCRIBES
    ----------
    odom (nav_msgs/msg/Odometry) - odometery information of the robot which
    consists of the distance from its starting point and the angle of the wheel
    """

    def __init__(self):
        """Initialize Flip node."""
        super().__init__('flip')
        self.create_timer(0.01, self.timer_cb)
        self.tf_broadcaster = tf2_ros.TransformBroadcaster(self)
        self.sub = self.create_subscription(Odometry, 'odom',
                                            self.odom_cb, 10)
        self.vel_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.robot_pos = 0
        self.flipped_once = False

    def timer_cb(self):
        """
        Publishm state of the robot at 100hz.

        This callback publishes velcoity commands
        to the turtle based on its odometry.
        """
        if self.robot_pos >= 6:
            u = Twist(linear=Vector3(x=-2.5, y=0.0, z=0.0),
                      angular=Vector3(x=0.0, y=0.0, z=0.0))
            self.vel_pub.publish(u)
            self.flipped_once = True
        elif self.robot_pos <= -8:
            u = Twist(linear=Vector3(x=2.5, y=0.0, z=0.0),
                      angular=Vector3(x=0.0, y=0.0, z=0.0))
            self.vel_pub.publish(u)
        elif not self.flipped_once:
            u = Twist(linear=Vector3(x=2.5, y=0.0, z=0.0),
                      angular=Vector3(x=0.0, y=0.0, z=0.0))
            self.vel_pub.publish(u)

    def odom_cb(self, msg):
        """
        Update odometry of the robot.

        Updates the odometry of the robot
        and publishes updated transform.

        Parameters
        ----------
        msg : nav_msgs/msg/Odometry
            Current robot odometry.

        """
        self.robot_pos = msg.pose.pose.position.x

        # Broadcast TF
        t = TransformStamped()
        t.header.stamp = msg.header.stamp
        t.header.frame_id = 'odom'
        t.child_frame_id = 'base_link'
        t.transform.translation.x = msg.pose.pose.position.x
        t.transform.translation.y = msg.pose.pose.position.y
        t.transform.translation.z = msg.pose.pose.position.z
        t.transform.rotation = msg.pose.pose.orientation

        self.tf_broadcaster.sendTransform(t)


def main():
    """Entry point for Flip node."""
    rclpy.init()
    node = Flip()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
