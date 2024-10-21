# ---- 通用机器人管理框架-----
# @brief: ros 通讯桥，用于ros通讯 ----

from modelTemplate import ModelTemplate
import threading

from typing import Callable, Tuple, List

import rospy


ROS_NODE_NAME = 'rosBridge'



class RosBridge(ModelTemplate):
    
    # ros 模块的状态： 0x00、0x01、 0x11、0x10
    # 0x10：错误|退出
    # 0x11: 错误|运行
    # 0x00：正常|退出
    # 0x01：正常|运行
    __rosState = 0x00
    __loggingManager = None
    __vehicleManager = None
    __quitEvent = threading.Event()
    __loopThread = None
    __modelManager = None

    __stateLock = threading.Lock()


    def __init__(self, modelNumber) -> None:
        super().__init__(modelNumber)

        rospy.init_node(ROS_NODE_NAME, anonymous=True, log_level=rospy.DEBUG, disable_signals = True)


    def loading(self) -> None:
        super().loading()
        self.__loopThread = threading.Thread(target=self.loop)
        self.__loopThread.daemon=True
        self.__loopThread.start()
        self.__rosState = 0x01

        
    
    def setModelBox(self, modelManager: object) -> None:
        super().setModelBox(modelManager)
        self.__modelManager = modelManager
        self.__vehicleManager = modelManager.getVehicleManager()
        self.__loggingManager = modelManager.getLoggingManager()


    def subscriberRegister(self,callback:Callable[[object], None], topic:str, type:object) -> None:
        '''
        @brief: 注册ros订阅
        @callback: 回调函数
        @topic: 话题名称
        @type: 数据类型
        '''
        rospy.Subscriber(topic, type, callback, queue_size = 1)
        pass


    def subscriberListRegisters(self, callbacks:List[Callable[[object], None]], topics:List[str], types:List[object]) -> None:
        '''
        @brief: 批量注册ros订阅
        @callbacks: 回调列表
        @topics: 话题列表
        @type: 类型列表
        '''

        if len(topics) != len(types) and len(topics) != len(callbacks):
            self.__loggingManager.LOG_OUT().error("ros 订阅失败：类型和话题数量不一致")
            return
        
        for topic, type, callback in zip(topics, types, callbacks):
                print(topic, type)
                rospy.Subscriber(topic, type, callback, queue_size = 1)



    def publisherHandleRegister(self, topic:str, type:object) -> rospy.Publisher:
        
        '''
        @brief: 用于注册发布者句柄。
        @topic: 话题名称
        @type: 数据类型

        @return :
                rospy.Publisher 返回发布实例
        '''
        return rospy.Publisher(topic, type, queue_size = 1)


    def publishByHandle(self, handle:object, message:object) -> None:
        handle.publish(message)


    def loop(self) ->None:
        # 开启ros事件循环
        rate = rospy.Rate(100)
        while not self.__quitEvent.is_set():
            
            # from std_msgs.msg import String
            # rospy.wait_for_message("/testasds", String, timeout=None)
            rospy.rostime.wallsleep(0.01)
           
            if (self.__rosState >> 4) != 0:
                self.__modelManager.updateStatus(self.modelNumber, 1)
            else:
                self.__modelManager.updateStatus(self.modelNumber, 0)

            rate.sleep()

        with self.__stateLock:
            mask = ~(1 << 0) & 0xff
            self.__rosState = self.__rosState & mask
        self.__loggingManager.LOG_OUT().info("rosbridge 模块退出完成")


    def getRosState(self) ->int:
        return self.__rosState


    def quit(self) -> None:
        self.__quitEvent.set()
        self.__loggingManager.LOG_OUT().info("收到退出信号")
        
        
        
        
if __name__ == '__main__':
    '''
        @brief : 用法
        
        -------------发布-------------
        1、注册发布控制头  publishHandle = RosBridge.publisherHandleRegister("ros_test", String)
        2、发布消息       RosBridge.publishByHandle(publishHandle, "message")
        
        -------------单订阅-------------
        1、注册订阅                     RosBridge.subscriberRegister(subscriber_callback, "/ros_test", String)
        
        -------------多订阅-------------
        1、定义回调函数列表             callbackList = [self.subscriber_callback, self.subscriber_callback, self.subscriber_callback]
        2、定义话题列表                 topicList = ["test_a", "test_b", "test_c"]
        3、定义话题类型列表             messageObjectList = [String, String, String]
        
        4、注册订阅                 RosBridge.subscriberListRegisters(callbackList,  topicList, messageObjectList)
        
        
    '''
    
    pass