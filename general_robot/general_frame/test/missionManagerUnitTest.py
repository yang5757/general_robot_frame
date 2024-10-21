'''
    @brief missionManager 单元测试
'''


from general_frame.master import Master
from general_frame.vehicle import Vehicle
from general_frame.missionItem import MissionItem
from general_frame.linkManager import LinkManager
from general_frame.loggingManager import LoggingManager
from general_frame.rosBridge import RosBridge


import signal
import sys
import time

import threading

runFalg = True

class PintNumberMissionItemTest(MissionItem):


    
    _condition  = threading.Condition()
    def __init__(self, type: str, vehicle: object) -> None:
        super().__init__(type, vehicle)

    def work(self) -> None:
        self.setMissionState(MissionItem.MissionState.RUNNING)
        with self._condition:
            for i in [1,2,3,4,5,6]:
                
                self._condition.wait_for(lambda: self.MissionControl() != MissionItem.Controller.PAUSE)
                print(i)
                status = self.MissionControl()
                if status == MissionItem.Controller.TERMINATION :
                    break
                
                time.sleep(2)
        self.setMissionState(MissionItem.MissionState.NONE)
        

class PintNumberMissionItem2Test(MissionItem):

    def __init__(self, type: str, vehicle: object) -> None:
        super().__init__(type, vehicle)

    def work(self) -> None:
        self.setMissionState(MissionItem.MissionState.RUNNING)
        for i in [100, 99, 88, 77]:
            print(i)
            time.sleep(2)
        self.setMissionState(MissionItem.MissionState.NONE)
        

class PintNumberMissionItem3Test(MissionItem):

    def __init__(self, type: str, vehicle: object) -> None:
        super().__init__(type, vehicle)

    def work(self) -> None:
        self.setMissionState(MissionItem.MissionState.RUNNING)
        for i in [1111, 2222, 3333, 4444, 5555, 6666, 7777, 8888, 9999]:
            print(i)
            time.sleep(2)
        self.setMissionState(MissionItem.MissionState.NONE)
        




class VehicleTest(Vehicle):

    _printNumberItem = None
    _printNumber2Item = None
    _printNumber3Item = None

    def __init__(self, vehiceManager: object, rosBridge: RosBridge, linkManager: LinkManager, loggingManager: LoggingManager) -> None:
        super().__init__(vehiceManager, rosBridge, linkManager, loggingManager)

    def updateState(self, state:int) -> None:
        pass

    def commonInit(self) -> None:
        self._printNumberItem = PintNumberMissionItemTest("printNumber", self)
        self._printNumber2Item = PintNumberMissionItem2Test("printNumber2", self)
        self._printNumber3Item = PintNumberMissionItem3Test("printNumber3", self)
        


    def destruction(self) -> None:
        pass



class MissionManagerUnitTest():
    
    __vehicle = None
    _master = None
    _rosbridge = None

    def __init__(self) -> None:
        self._master = Master()
        
        modelManager = self._master.getModelManager()
        vehicleManager = modelManager.getVehicleManager()
        self.rosbridge = modelManager.getRosBridge()
        linkManager = modelManager.getLinkManager()
        loggingManager = modelManager.getLoggingManager()

        self.__vehicle = VehicleTest(vehicleManager, self.rosbridge, linkManager, loggingManager)
        self.__vehicle.commonInit()
        vehicleManager.setVehicle(self.__vehicle)
        
    def getVehicle(self)->Vehicle:
        return self.__vehicle

    
    def pintNumberMission(self):
        '''
            @brief : 单任务测试
        '''
        master = Master()
        modelManager = master.getModelManager()
        missionManager = modelManager.getMissionManager()
        result = missionManager.submitTask(self.__vehicle._printNumberItem)
        print(f"result: {result}")
        
    def printNumberMultMissionConcurrency(self):
        '''
            @brief : 多任务并发测试
        '''
        master = Master()
        modelManager = master.getModelManager()
        missionManager = modelManager.getMissionManager()
        result = missionManager.submitTask(self.__vehicle._printNumberItem)
        result = missionManager.submitTask(self.__vehicle._printNumber2Item)
        result = missionManager.submitTask(self.__vehicle._printNumber3Item)
        

    def printNumberMultMissionSerial(self):
        '''
            @brief : 多任务串行测试
        '''
        master = Master()
        modelManager = master.getModelManager()
        missionManager = modelManager.getMissionManager()
        result = missionManager.submitTask(self.__vehicle._printNumberItem)
        result = missionManager.submitTask(self.__vehicle._printNumberItem)
        result = missionManager.submitTask(self.__vehicle._printNumberItem)
        result = missionManager.submitTask(self.__vehicle._printNumberItem)



def test_main() -> None:
    missionTest = MissionManagerUnitTest()
    missionTest.pintNumberMission()
    vehicle = missionTest.getVehicle()
    vehicle._printNumberItem.setMissionControl(MissionItem.Controller.PAUSE)
    
    
    __loopThread = threading.Thread(target=control, args=(vehicle,))
    __loopThread.daemon=True
    __loopThread.start()
    
    # missionTest.printNumberMultMissionSerial()
    missionManager = missionTest._master.getModelManager().getMissionManager()

    signal.signal(signal.SIGINT, lambda signum, handler:(setattr(sys.modules[__name__], "runFalg", False)))
    try:
        while runFalg:
            missionInfo = missionManager.getMissionsInfo()
            print(missionInfo)
            missionTest._master.updateMasterStatus()
            time.sleep(1)
    except SystemExit:
        print("机器人管理平台下线-----")
        missionTest._master.quit()
        

def control(vehicle):
    time.sleep(5)
    with vehicle._printNumberItem._condition:
        vehicle._printNumberItem.setMissionControl(MissionItem.Controller.CONTINUE)
        vehicle._printNumberItem._condition.notify_all()
        
    time.sleep(2)
    vehicle._printNumberItem.setMissionControl(MissionItem.Controller.PAUSE)
        # vehicle._printNumberItem._condition.notify_all()
    time.sleep(10)
    with vehicle._printNumberItem._condition:
        vehicle._printNumberItem.setMissionControl(MissionItem.Controller.CONTINUE)
        vehicle._printNumberItem._condition.notify_all()
    
    