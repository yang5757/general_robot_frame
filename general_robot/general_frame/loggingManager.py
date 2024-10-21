# ---- 通用机器人管理框架-----
# @brief: 日志管理类，包含所有日志功能 ---

from logTemplate import LogTemplate
import os
from modelTemplate import ModelTemplate

import rospy

class LoggingManager(ModelTemplate):

    # 日志系统的状态
    # -1：异常
    # 0:  正常
    log_state = 0
    __specific_log = None
    __modelManager = None

    def __init__(self,modelNumber) -> None:
        super().__init__(modelNumber)


    def loading(self) -> None:
        super().loading()
        self.initLoggingPath(self.__specific_log.logPath)


    def setLogInstance(self, log:LogTemplate) -> None:
        '''
            @brief : 指定自定义log实例
            @log  : log实例
        '''
        self.__specific_log = log



    # 初始化日志路径
    def initLoggingPath(self,log_path) -> bool:
        if not self.createLogFolder(log_path):
            self.log_state = -1
            return False
        else:
            self.__specific_log.commonInit(log_path = log_path)
        return True

    def createLogFolder(self, log_path) -> bool:
        try:
            if not os.path.exists(log_path): 
                os.mkdir(log_path)
        except Exception as e:
            print(f"创建目录失败：{e}")
            self.log_state = -1
            self.__modelManager.updateStatus(self.modelNumber, self.log_state)
            return False
        return True
    
    # @use: LOG_OUT.debug("message")
    def LOG_OUT(self) -> LogTemplate:
        return self.__specific_log
    

    def setModelBox(self, modelManager: object) -> None:
        super().setModelBox(modelManager)
        self.__modelManager = modelManager

    
    def quit(self) -> None:
        super().quit()



if __name__ == '__main__':
    '''
        @brief: 用法
        
        1、 创建自定义日志实例              logInstance = LogTemplate()
        2、 将实例放入logManager管理        LoggingManager.setLogInstance(logInstance)
        3、 loading载入功能                 LoggingManager.loading()
        
        4、 使用日志                        LoggingManager.LOG_OUT().debug("debug")
        
    
    '''
    
    pass



