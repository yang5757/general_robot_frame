# ---- 通用机器人管理框架-----
# @brief: 模块管理类，负责加载模块，已经维护模块状态


from loggingManager import LoggingManager
from rosBridge import RosBridge
from vehicleManager import VehicleManager
from linkManager import LinkManager
from missionManager import MissionManager

import threading





# 管理所有的模块
class ModelManager():
    
    # 表示各模块的状态，1为异常，0为正常，可组合
    # 0x00001 : 任务模块异常     编号： 1
    # 0x00010 : 连接模块异常                2
    # 0x00100 : 机器人模块异常                  3
    # 0x01000 : ros模块异常                         4
    # 0x10000 ：日志模块异常                            5
    __modelStatus = 0x00000

    __lock = threading.Lock()

    __name = "ModelManager"

    __loggingManager = None
    __rosBridge = None
    __vehicleManager = None
    __linkManager = None
    __missionManager = None

    def __str__(self) -> str:
        return f"{ModelManager.__name__}"

    def __init__(self) -> None:
        self.__loggingManager = LoggingManager(5)
        self.__rosBridge = RosBridge(4)
        self.__vehicleManager = VehicleManager(3)
        self.__linkManager = LinkManager(2)
        self.__missionManager = MissionManager(1)


    def initModelBox(self) -> None:
        self.__loggingManager.setModelBox(self)
        self.__rosBridge.setModelBox(self)
        self.__vehicleManager.setModelBox(self)
        self.__linkManager.setModelBox(self)
        self.__missionManager.setModelBox(self)


    def getLoggingManager(self) -> LoggingManager:
        return self.__loggingManager
    
    def getRosBridge(self) -> RosBridge:
        return self.__rosBridge
    
    def getVehicleManager(self) -> VehicleManager:
        return self.__vehicleManager
    
    def getLinkManager(self) -> LinkManager:
        return self.__linkManager
    
    def getMissionManager(self) -> MissionManager:
        return self.__missionManager


    def quit(self) -> None:
        self.__missionManager.quit()
        self.__vehicleManager.quit()
        self.__linkManager.quit()
        self.__loggingManager.quit()
        

    def loadModel(self) -> bool:
        # @brief: 加载模块

        self.__loggingManager.loading()
        self.__rosBridge.loading()
        self.__vehicleManager.loading()
        self.__missionManager.loading()
        self.__linkManager.loading()

    def getStatus(self) -> int:
        return self.__modelStatus
    
    def updateStatus(self, model:int, state:int) -> None:
        '''
            @brief : 更新模块状态
            @model : 模块编号
            @state : 状态值 1:异常  0:正常
        '''
        with self.__lock:
            if model == 1:          # 任务模块
                if state == 1: # 异常
                    self.setBit(model)
                else:
                    self.clearBit(model)
            elif model == 2:        # 链接模块
                if state == 1: # 异常
                    self.setBit(model)
                else:
                    self.clearBit(model)
            elif model == 3:        # 机器人模块
                if state == 1: # 异常
                    self.setBit(model)
                else:
                    self.clearBit(model)
            elif model == 4:        # ros模块
                if state == 1: # 异常
                    self.setBit(model)
                else:
                    self.clearBit(model)
            elif model == 5:        # 日志模块
                if state == 1: # 异常
                    self.setBit(model)
                else:
                    self.clearBit(model)            
    

    def setBit(self, position:int) -> None:
        '''
            @brief : 将position位置1

        '''
        mask = 1 << position
        self.__modelStatus = self.__modelStatus | mask
    

    def clearBit(self, position:int) -> None:
        '''
            @brief : 将position位置0

        '''
        mask = ~(1 << position)
        self.__modelStatus =  self.__modelStatus & mask



