# ---- 通用机器人管理框架-----
# @brief: Master类，整个程序的核心 ----

from enum import Enum
from modelManager import ModelManager



def Singleton(cls):   #这是一个函数，目的是要实现一个“装饰器”，而且是对类型的装饰器
    '''
    cls:表示一个类名，即所要设计的单例类名称，
        因为python一切皆对象，故而类名同样可以作为参数传递
    '''
    instance = {}
 
    def singleton(*args, **kargs):
        if cls not in instance:
            instance[cls] = cls(*args, **kargs)#如果没有cls这个类，则创建，并且将这个cls所创建的实例，保存在一个字典中
        return instance[cls]
 
    return singleton


@Singleton
class Master(object):

    # 核心的状态
    class StatusMaster(Enum):
        ERROR = -1,
        NORMAL = 0

    # _instance = None

    # 外部不能修改，只能由master修改
    __masteStatus = StatusMaster.NORMAL

    __modelManager = None

    __logHandle = None

    def __init__(self) -> None:
        self.__modelManager = ModelManager()
        self.__modelManager.initModelBox()
        # self.__logHandle = self.__modelManager.getLoggingManager().LOG_OUT()


    def getModelManager(self) -> ModelManager:
        return self.__modelManager

    def quit(self) -> None :
        self.__modelManager.quit()

    def getMasterStatus(self) -> StatusMaster:
        return self.__masteStatus
    
    # 根据modelManager 更新master状态
    def updateMasterStatus(self) -> None:
        if self.__modelManager.getStatus() != 0:
            self.__masteStatus = self.StatusMaster.ERROR
            errorStr = f"发生错误，错误码：{self.__modelManager.getStatus()}"
            self.__modelManager.getLoggingManager().LOG_OUT().error(errorStr)
        else:
            self.__masteStatus = self.StatusMaster.NORMAL
