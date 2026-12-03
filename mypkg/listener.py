import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16


class Listener(Node):
    def __init__(self):
        super().__init__("listener")  #Nodeのオブジェクトとしての初期化
        self.sub = self.create_subscription(Int16, "countup", self.cb, 10)

    def cb(self, msg):  #メッセージを受け取ったときに呼ばれる
        self.get_logger().info("Listen: %d" % msg.data)


def main():
    rclpy.init()              #変更: ここで初期化
    node = Listener()
    rclpy.spin(node)
