# ---- 通用机器人管理框架-----
# @brief: 通讯连接管理器，用来打开和关闭网络连接 -----


from modelTemplate import ModelTemplate
from linkInterface import LinkInterface

import threading
import time



class LinkManager(ModelTemplate):
    
    __link = None

    __loggingHandle = None
    __modelManager = None
    __loopFlag = False
    __loopThread = None


    def __init__(self, modelNumber) -> None:
        super().__init__(modelNumber)
    
    def setModelBox(self, modelManager: object) -> None:
        super().setModelBox(modelManager)
        self.__modelManager = modelManager
        self.__loggingHandle =  modelManager.getLoggingManager().LOG_OUT()
    

    def getLink(self) -> LinkInterface:
        return self.__link

    def loading(self) -> None:
        super().loading()

    # def setLink(self, link:LinkInterface) -> None:
    #     self.__link = link


    def addLink(self, link:LinkInterface) ->None:
        '''
            @brief : 添加一个链接实例
        '''

        if self.__link == None:
            self.__link = link
            self.__loopFlag = True
            self.__loopThread = threading.Thread(target=self.updateLinkState)
            self.__loopThread.daemon = True
            self.__loopThread.start()
            

    def updateLinkState(self) -> None:
        while self.__loopFlag:
            linInfo = self.__link.getLinkInfo()
            if linInfo["state"].value == LinkInterface.StateLink.CONNECTED.value:
                self.__modelManager.updateStatus(self.modelNumber, 0)
            else:
                self.__modelManager.updateStatus(self.modelNumber, 1)
            time.sleep(2)

    def quit(self) -> None:
        self.__loopFlag = False

        print("linkManager quit")