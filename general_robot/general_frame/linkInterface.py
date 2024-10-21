
from enum import Enum
from loggingManager import LoggingManager


class LinkInterface():
    class TypeLink(Enum):
        UDP = 0,
        TCP = 1,
        MQTT = 2

    class StateLink(Enum):
        DISCONNECT = 0,
        CONNECTED = 1,


    _name = None        # 连接名称
    _typeLink = None    # 连接方式
    _loggingManager = None # 日志管理模块

    _stateLink = StateLink.DISCONNECT  # 连接状态


    def __init__(self, name:str, type:TypeLink, loggingManager:LoggingManager) -> None:
        self._name = name
        self._typeLink = type
        self._loggingManager = loggingManager

    def connect(self) -> None:
        pass


    def disconnect(self) -> None:
        pass

    def send(self, pack:dict) -> bool:
        '''
            @brief: 发送数据
            @pack: 要发送的信息，以字典的形式
                   TCP | UDP :  {"payload" : "data"}      
                    MQTT :  {
                                "topic"     : "/str",
                                "payload"   : "data",
                                "qos"       :  int,
                                "retain"    :  bool,
                                "properties":  MQTTv5.0
                            }
            @return:
                bool: 发送成功返回true,否则false
        '''

        pass

    def receive(self) -> None:
        '''
            @brief: 接收数据
        '''

        pass
    
    def getLinkInfo(self) -> dict:
        '''
            @brief: 返回链接信息

            @return: 
                    dict: 包含链接名称、类型和状态的字典
        '''
        return {
                "name" : self._name, 
                "type" : self._typeLink, 
                "state" : self._stateLink
            }
    