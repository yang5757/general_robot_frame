

from rosBridge import RosBridge
from linkInterface import LinkInterface
from loggingManager import LoggingManager

from linkManager import LinkManager
from linkInterface import LinkInterface

from missionManager import MissionManager

import abc

class Vehicle(abc.ABC):

    _rosBridge = None
    _linkManager = None
    _link = None
    _vehiceManager = None
    _loggingManager = None
    _missionManager = None
    logHandle = None

    def __init__(self, vehiceManager:object, rosBridge:RosBridge, linkManager:LinkManager, loggingManager:LoggingManager, missionManager:MissionManager) -> None:
        self._rosBridge = rosBridge
        self._linkManager = linkManager
        self._vehiceManager = vehiceManager
        self._loggingManager = loggingManager
        self._missionManager = missionManager
        



    @abc.abstractmethod
    def updateState(self, state:int) -> None:
        self._vehiceManager.updateState(state)

    @abc.abstractmethod
    def commonInit(self) -> None:
        '''
            @brief: 此函数执行模块初始化

        '''
        self.logHandle = self._loggingManager.LOG_OUT()
        # self._link = LinkInterface()
        # self._linkManager.addLink(self._link)
        pass

    @abc.abstractmethod
    def destruction(self) -> None:
        # @brief: 模块销毁
        pass


    
    


