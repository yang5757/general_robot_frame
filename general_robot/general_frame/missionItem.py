# ---- 通用机器人管理框架-----
# @brief: 任务实体类 ----

from enum import Enum
import threading
import time

from functools import wraps

class MissionItem():
    
    class Controller(Enum):
        CONTINUE = 0
        PAUSE = 1
        TERMINATION = 2

    class MissionState(Enum):
        NONE = 0,
        RUNNING = 1,
        PAUSE = 2 

    __type = None  # 任务标识，相同标识的任务不能同步执行
    __taskId = None

    __controlFalg = Controller.TERMINATION  # 任务控制标志

    __state = MissionState.NONE

    __vehicle = None # 任务所属者

    __lockControl = threading.Lock()
    __lockState = threading.Lock()

    event = threading.Event()


    def __init__(self, type:str, taskId:str, vehicle:object, logHandle) -> None:
        self.__type = type
        self.__vehicle = vehicle
        self.__taskId = taskId
        self.logHandle = logHandle
        pass
    
    @property
    def vehicle(self)-> object:
        return self.__vehicle
    
    @property
    def taskId(self):
        return self.__taskId
    
    @property
    def taskType(self):
        return self.__type


    def startMission(self) -> None:
        self.setMissionControl(MissionItem.Controller.CONTINUE)
        self.setMissionState(MissionItem.MissionState.RUNNING)
        self.logHandle.info("当前任务类型：{type}, 任务id：{id}, 状态：{state}".format(type=self.taskType, id=self.taskId, state=self.__state))
        
    def finishMission(self) -> None:
        self.setMissionState(MissionItem.MissionState.NONE)
        self.logHandle.info("当前任务类型：{type}, 任务id：{id}, 状态：{state}".format(type=self.taskType, id=self.taskId, state=self.__state))

    def missionDecorator(func):
        @wraps(func)
        def wrapper(self, *args, **kwargs):
            
            self.startMission()
            start_time = time.time()
            func(self,*args, **kwargs)
            end_time = time.time()
            self.logHandle.info("当前任务类型：{type}, 任务id：{id} 任务耗时： {time}s".format(type = self.taskType, id=self.taskId,time = (end_time - start_time)))
            self.finishMission()
        return wrapper

    @missionDecorator
    def work(self) -> None:
        '''
            @brief: 任务的执行体
        '''
        pass


    def getMissionItemInfo(self) -> dict:
        '''
            @brief : 返回任务信息

            @return : 
                    dict : 以字典的形式返回任务信息
        '''

        return {
                    "type" : self.__type,
                    "state" : self.__state
                }
    

    def setMissionState(self, state:MissionState) ->None:
        with self.__lockState:
            self.__state = state
            self.logHandle.info("当前任务类型：{type}, 状态切换：{state}".format(type = self.taskType, state=self.__state))

    def setMissionControl(self, action:Controller) ->None:
        with self.__lockControl:
            self.__controlFalg = action
            self.logHandle.info("当前任务类型：{type}, 控制切换：{action}".format(type = self.taskType, action=self.__controlFalg))
            self.event.set()
        
    def missionControl(self)->Controller:
        return self.__controlFalg
        