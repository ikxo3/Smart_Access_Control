# -*- coding: utf-8 -*-
from mfrc522 import SimpleMFRC522  # type: ignore
import signal
from .gpio_manager import GPIOManager, TimeoutException

class RFIDReader:
    def __init__(self, gpio_manager, allowed_uids=None):
        self.reader = SimpleMFRC522()
        self.gpio = gpio_manager
        self.allowed_uids = allowed_uids or ['109728371413', '6515339939']
    
    def read_card(self, timeout=5):
        try:
            signal.alarm(timeout)  
            id, text = self.reader.read()
            signal.alarm(0) 
            return id, text
        except TimeoutException:
            return None, None
    
    def is_authorized(self, uid):
        return str(uid) in self.allowed_uids