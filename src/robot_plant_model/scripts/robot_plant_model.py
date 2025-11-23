#!/usr/bin/env python3

import rospy
from std_msgs.msg import String

def talker():
    pub = rospy.Publisher('plant_status', String, queue_size=10)
    rospy.init_node('robot_plant_model', anonymous=True)
    rate = rospy.Rate(1)  # 1 Hz
    while not rospy.is_shutdown():
        status_msg = "Plant is healthy"
        rospy.loginfo(status_msg)
        pub.publish(status_msg)
        rate.sleep()

if __name__ == '__main__':
    try:
        talker()
    except rospy.ROSInterruptException:
        pass
