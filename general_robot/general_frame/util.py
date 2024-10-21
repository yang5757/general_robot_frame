

import os
import io
import yaml
import time


def ensure_directory_exists(path:str) -> bool:
    """
    确保给定的路径存在，如果不存在则创建它。
    :param path: 要检查和创建的路径
    """
    try:
        if not os.path.exists(path):
            os.makedirs(path)
            print(f"Directory created: {path}")
            return True
        else:
            print(f"Directory already exists: {path}")
            return True
    except OSError as e:
        print(f"Error creating directory {path}: {e}")
        return False
    

def getConfigData(configFilePath):     #读取配置文件 获取配置文件数据 getConfigData(文件路径)
    with io.open(configFilePath,"r+",encoding='utf-8') as configData:
        return yaml.safe_load(configData)



def saveConfigFile(configData,configFilePath):    #保存配置文件 saveConfigFile(数据，文件路径)
    with io.open(configFilePath,"w+",encoding='utf-8') as configFile:
        yaml.dump(configData,configFile)



def cleanConfigData(configData,configFilePath):  #清空配置文件数据,原文件数据以.bak+时间戳保存 cleanConfigData(数据，文件路径)
    configTemp = getConfigData(configFilePath)
    saveConfigFile(configTemp,configFilePath+".bak"+str(time.time()))
    configData = []
    saveConfigFile(configData,configFilePath)