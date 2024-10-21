# ---- 通用机器人管理框架-----
# @brief: 日志模版类，用于规范日志接口 ---

import util as Util

class LogTemplate():

    logPath = None

    def __init__(self, logPath) -> None:
        Util.ensure_directory_exists(logPath)
        self.logPath = logPath

    def commonInit(self, **kwargs):
        pass

    def debug(self, message:str) -> None:
        pass

    def info(self, message:str) -> None:
        pass

    def warning(self, message:str) -> None:
        pass

    def error(self, message:str) -> None:
        pass

    def critical(self, message:str) -> None:
        pass
    