# ---- 通用机器人管理框架-----
# @brief: 任务管理类，用来执行任务、修改任务 ----

from modelTemplate import ModelTemplate
import concurrent.futures
from missionItem import MissionItem
import queue

import threading
import time




MAX_CONCURRENT_MISSION_NUMS = 5     # 最大线程池容量

MAX_MISSION_QUEUE_NUMS =  10        # 最大任务队列容量

class MissionManager(ModelTemplate):


    __threadPool = None

    __loopThread = None

    __lock = threading.Lock()

    __loggingHandle = None

    __currentMissionNums = 0   # 当前执行的任务数
    __currentMissionDict = {}  # 当前正在执行的任务字典

    __missionQueueDict = {}    # 总任务队列字典

    __loopFlag = False # 任务分配开关

    

    def __init__(self, modelNumber) -> None:
        super().__init__(modelNumber)

        # 开启任务线程池
        self.__threadPool = concurrent.futures.ThreadPoolExecutor(MAX_CONCURRENT_MISSION_NUMS)
        # 开启任务分发线程
        self.__loopFlag = True
        self.__loopThread = threading.Thread(target=self.distributeLoop)
        self.__loopThread.daemon = True
        self.__loopThread.start()


    def setModelBox(self, modelManager: object) -> None:
        super().setModelBox(modelManager)
        self.__loggingHandle = modelManager.getLoggingManager().LOG_OUT()
    

    def loading(self) -> None:
        super().loading()

    def quit(self) -> None:
        self.__loopFlag = False

        self.__threadPool.close_thread_pool()

        print("missionManager quit")


    def submitTask(self, missionItem:MissionItem) -> bool:
        '''
            @brief : 将任务放入队列
            @missionItem : 任务实例

            @return : 
                    bool : true, 添加成功, false, 添加失败
        '''
        with self.__lock:
            type = missionItem.getMissionItemInfo()["type"]
            if bool(self.__missionQueueDict) == False:
                # 创建队列，并将任务放入队列中
                q = queue.Queue(MAX_MISSION_QUEUE_NUMS)
                self.queuePutSafe(q, missionItem)
                self.__missionQueueDict = dict({type : q})
            else:
                # 查找是否存在该类型任务的队列
                if type in self.__missionQueueDict:
                    q = self.__missionQueueDict[type]
                    self.queuePutSafe(q, missionItem)
                elif len(self.__missionQueueDict) < MAX_CONCURRENT_MISSION_NUMS:
                    # 没找到，是新类型任务
                    q = queue.Queue(MAX_MISSION_QUEUE_NUMS)
                    self.queuePutSafe(q, missionItem)
                    self.__missionQueueDict[type] =  q
                else:
                    self.__loggingHandle.error("任务添加失败，任务池已满")
                    return False
        return True
        

    def getMissionsInfo(self) -> dict:
        return {
            "currentMissionNums" : self.__currentMissionNums,
            "currentMissionDict" : self.__currentMissionDict

        }


    
    def distributeLoop(self) ->None:
        '''
            @brief : 任务分发

        '''
        while self.__loopFlag:
            # 查看线程池状态
            if self.__currentMissionNums  == 0:
                # 无任务
                if bool(self.__missionQueueDict):
                    self.putItemToPool([])
            else:
                # 有任务
                deleteList = []
                ignoreTypes = [] # 存储执行中的任务类型
                for type, item in self.__currentMissionDict.items():
                    itemInfo = item.getMissionItemInfo()
                    if itemInfo["state"].value == MissionItem.MissionState.NONE.value:
                        # 空闲中
                        
                        deleteList.append(type)
                        self.__currentMissionNums = self.__currentMissionNums -1
                    else:
                        # 忙线中
                        ignoreTypes.append(type)
                        pass
                for i in deleteList:
                    self.__currentMissionDict.pop(i)
                # 判断同步任务和异步任务
                self.putItemToPool(ignoreTypes)
            time.sleep(1)
            
        
        
            
                


    def putItemToPool(self, ignoreType:list) ->None:
        '''
            @brief : 遍历任务队列，向线程池提交任务
            @ignoreType : 忽略的任务类型列表
        '''
        
        with self.__lock:
            deleteList = []
            for type, q in self.__missionQueueDict.items():
                isPut = True
                if ignoreType:
                    for igT in ignoreType:
                        if type == igT:
                            isPut = False
                
                if isPut:
                    item = q.get()
                    self.__threadPool.submit(item.work)
                    self.__currentMissionNums = self.__currentMissionNums + 1
                    self.__currentMissionDict[type] = item
                    if q.empty():
                    #     # 删除空任务队列
                        deleteList.append(type)
            for i in deleteList:
                self.__missionQueueDict.pop(i)            
            


        
    def clearQueueMissionUseType(self, type:str):
        '''
            @brief : 删除指定类型的所有任务
        '''
        with self.__lock:
            if type in self.__currentMissionDict:
                currentMission = self.__currentMissionDict[type]
                currentMission.setMissionControl(MissionItem.Controller.TERMINATION) #终止当前任务
                currentMission.setMissionState(MissionItem.MissionState.NONE) #终止当前任务
                if type in self.__missionQueueDict:
                    self.__missionQueueDict.pop(type)  # 删除指定类型的所有任务
        





    def queuePutSafe(self, q:queue.Queue, thing:object) -> None:
        try:
            q.put(thing)
        except queue.Full as e:
            print("添加失败，队列已满")
            self.__loggingHandle.warning("添加失败，队列已满")
        except queue.ValueError as e:
            self.__loggingHandle.error("添加失败: "+ e)
            print(f"添加失败: {e}")

    


    def updateQueue(self) -> None:
        '''
            @brief : 更新任务队列状态，包括清除无效任务。
        '''
        for key, q in self.__missionQueueDict:
            q.get()


if __name__ == '__main__':
    '''
        @brief : 用法
        
        1、创建任务实例             mission = MissionItem()
        2、重写任务work方法
        3、放入任务池               MissionManager.submitTask(mission) 
        
        4、查看任务池状态           info = MissionManager.getMissionsInfo()
    '''
    
    pass