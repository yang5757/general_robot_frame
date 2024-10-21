'''
    @brief linkManager 单元测试
'''
from general_frame.master import Master
from general_frame.linkManager import LinkManager

import signal
import sys
import time

import threading


runFalg = True


class LinkManagerUnitTest():
    
    
    _master = None

    def __init__(self) -> None:
        self._master = Master()
        
        



def test_main() -> None:
    link = LinkManagerUnitTest()
    
    signal.signal(signal.SIGINT, lambda signum, handler:(setattr(sys.modules[__name__], "runFalg", False)))
    
    try:
        while runFalg:
            time.sleep(1)
    except SystemExit:
        print("机器人管理平台下线-----")
        link._master.quit()