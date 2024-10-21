'''
    @brief rosBridge 单元测试
'''

import signal
import sys
import time

from general_frame.master import Master
from general_frame.rosBridge import RosBridge

from std_msgs.msg import String



runFalg = True


class RosBridgeUnitTest():
    master = None


    def rosBridge_publish(self) -> None:
        '''
            @brief ros发布测试
        '''
        master = Master()
        modelManager = master.getModelManager()
        rosBridge = modelManager.getRosBridge()
        self.publishHandle = None
        self.publishHandle = rosBridge.publisherHandleRegister("ros_test", String)

    def ros_subscriber_single(self) -> None:
        '''
            @brief ros单订阅测试
        '''

        master = Master()
        modelManager = master.getModelManager()
        rosBridge = modelManager.getRosBridge()
        rosBridge.subscriberRegister(self.subscriber_callback, "/ros_test", String)

    def subscriber_callback(self, data:String) -> None:
        print(data.data)

    def ros_subscriber_mult(self) -> None:
        '''
            @brief ros多订阅测试
        '''
        master = Master()
        modelManager = master.getModelManager()
        rosBridge = modelManager.getRosBridge()
        callbackList = [self.subscriber_callback, self.subscriber_callback, self.subscriber_callback]
        topicList = ["test_a", "test_b", "test_c"]
        messageObjectList = [String, String, String]
        rosBridge.subscriberListRegisters(callbackList,  topicList, messageObjectList)
        


def test_main() -> None:
    global runFalg
    rosBridgeUnitTest = RosBridgeUnitTest()
    rosBridgeUnitTest.master = Master()
    modelManager = rosBridgeUnitTest.master.getModelManager()

    rosBridge = modelManager.getRosBridge()
    publishHandle = None
    publishHandle = rosBridge.publisherHandleRegister("ros_test", String)
    # rosBridgeUnitTest.ros_subscriber_single()
    rosBridgeUnitTest.ros_subscriber_mult()
    

    
    signal.signal(signal.SIGINT, lambda signum, handler:(setattr(sys.modules[__name__], "runFalg", False)))
    try:
        while runFalg:
            rosBridgeUnitTest.master.updateMasterStatus()
            rosBridge.publishByHandle(publishHandle, "test test test")
            time.sleep(1)
    except SystemExit:
        print("机器人管理平台下线-----")
        rosBridgeUnitTest.master.quit()


