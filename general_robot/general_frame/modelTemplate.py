import abc



# 模块的模版
class ModelTemplate(abc.ABC):
    
    __modelBox = None
    modelNumber = None

    def __init__(self, modelNumber) -> None:
        self.modelNumber

    @abc.abstractmethod
    def setModelBox(self, modelManager: object) -> None:
        self.__modelBox = modelManager

    @abc.abstractmethod
    def loading(self) -> None:
        pass

    @abc.abstractmethod
    def quit(self) -> None:
        pass