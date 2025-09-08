# -*- coding: utf-8 -*-
from time import sleep, time
from .gpio_manager import GPIOManager

class DistanceSensor:
    def __init__(self, gpio_manager):
        self.gpio = gpio_manager
    
    def get_distance(self):
        self.gpio.set_output(self.gpio.TRIG, True)
        sleep(0.00001)
        self.gpio.set_output(self.gpio.TRIG, False)

        start_time = time()
        stop_time = time()

        while self.gpio.get_input(self.gpio.ECHO) == 0:
            start_time = time()

        while self.gpio.get_input(self.gpio.ECHO) == 1:
            stop_time = time()

        # حساب المسافة
        elapsed = stop_time - start_time
        distance = (elapsed * 34300) / 2
        return distance