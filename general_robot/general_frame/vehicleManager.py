# ---- 通用机器人管理框架-----
# @brief: 机器人类，用于创建和管理通用机器人--------

from modelTemplate import ModelTemplate

from vehicle import Vehicle



class VehicleManager(ModelTemplate):
    
    __state = None
    __rosBridge = None
    __loggingManager = None
    __loggingHandle = None
    __vehicle = None
    __linkManaegr = None
    __modelManager = None

    def __init__(self, modelNumber) -> None:
        super().__init__(modelNumber)

    def setModelBox(self, modelManager: object) -> None:
        super().setModelBox(modelManager)
        self.__modelManager = modelManager
        self.__rosBridge = modelManager.getRosBridge()
        self.__loggingManager = modelManager.getLoggingManager()
        self.__linkManaegr = modelManager.getLinkManager()
        self.__loggingHandle = self.__loggingManager.LOG_OUT()

    def loading(self) -> None:
        super().loading()
        if self.__vehicle == None:
            return
        self.__vehicle.commonInit()



    def updateState(self, state:int) -> None:
        self.__state = state
        self.__modelManager.updateStatus(self.modelNumber, self.__state)

    
    def quit(self) -> None:
        self.__vehicle.destruction()

        print("vehicleManager quit")

    def setVehicle(self, vehicle:Vehicle)-> None:
        self.__vehicle = vehicle
        