# -*- coding: utf-8 -*-
import RPi.GPIO as GPIO
from time import sleep, time
import signal

class GPIOManager:
    def __init__(self):
        GPIO.setmode(GPIO.BOARD)
        GPIO.setwarnings(False)
        
        # define GPIO pins
        self.TRIG = 16
        self.ECHO = 18
        self.LED_GREEN = 11
        self.LED_RED = 13
        self.LED_BLUE = 15
        
        # setup GPIO pins
        GPIO.setup(self.TRIG, GPIO.OUT)
        GPIO.setup(self.ECHO, GPIO.IN)
        GPIO.setup(self.LED_GREEN, GPIO.OUT)
        GPIO.setup(self.LED_RED, GPIO.OUT)
        GPIO.setup(self.LED_BLUE, GPIO.OUT)
        
        # setup signal handler for timeout
        signal.signal(signal.SIGALRM, self.timeout_handler)
    
    def timeout_handler(self, signum, frame):
        raise TimeoutException()
    
    def cleanup(self):
        GPIO.cleanup()
    
    def set_output(self, pin, state):
        GPIO.output(pin, state)
    
    def get_input(self, pin):
        return GPIO.input(pin)

class TimeoutException(Exception):
    pass