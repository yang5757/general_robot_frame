
'''
    @brief : vehicle单元测试
'''


import signal
import sys
import time


from general_frame.linkManager import LinkManager
from general_frame.loggingManager import LoggingManager
from general_frame.rosBridge import RosBridge
from general_frame.vehicle import Vehicle
from general_frame.vehicleManager import VehicleManager

from general_frame.master import Master



runFalg = True


class VehicleTest(Vehicle):

    def __init__(self, vehiceManager: VehicleManager, rosBridge: RosBridge, linkManager: LinkManager, loggingManager: LoggingManager) -> None:
        super().__init__(vehiceManager, rosBridge, linkManager, loggingManager)



    def updateState(self, state:int) -> None:
        pass

    def commonInit(self) -> None:
        '''
            @brief: 此函数执行模块初始化

        '''
        pass

    def destruction(self) -> None:
        # @brief: 模块销毁
        pass
    



def test_main():
    global runFalg
    master = Master()
    modelManager = master.getModelManager()

    vehicle =  VehicleTest(modelManager.getVehicleManager(), modelManager.getRosBridge, modelManager.getLinkManager(), modelManager.getLoggingManager())

    
    signal.signal(signal.SIGINT, lambda signum, handler:(setattr(sys.modules[__name__], "runFalg", False)))
    try:
        while runFalg:
            master.updateMasterStatus()
            time.sleep(1)
    except SystemExit:
        print("机器人管理平台下线-----")
        master.quit()



    