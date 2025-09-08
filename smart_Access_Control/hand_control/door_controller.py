# -*- coding: utf-8 -*-
from time import sleep
from .distance_sensor import DistanceSensor
from .rfid_reader import RFIDReader
import RPi.GPIO as GPIO
class DoorController:
    def __init__(self, gpio_manager):
        self.gpio = gpio_manager
        self.distance_sensor = DistanceSensor(gpio_manager)
        self.rfid_reader = RFIDReader(gpio_manager)
    
    def open_door(self):
        print("✅ Access Granted")
        self.gpio.set_output(self.gpio.LED_GREEN, GPIO.HIGH)
        sleep(1)

        dist = self.distance_sensor.get_distance()
        print(f"📏 Distance: {dist:.2f} cm")

        sleep(5)
        self.gpio.set_output(self.gpio.LED_GREEN, GPIO.LOW)
    
    def access_denied(self):
        print("❌ Access Denied")
        for _ in range(3):
            self.gpio.set_output(self.gpio.LED_RED, GPIO.HIGH)
            self.gpio.set_output(self.gpio.LED_BLUE, GPIO.HIGH)
            sleep(0.5)
            self.gpio.set_output(self.gpio.LED_RED, GPIO.LOW)
            self.gpio.set_output(self.gpio.LED_BLUE, GPIO.LOW)
            sleep(0.5)
    
    def open_door_by_card(self):
        """open door using RFID card"""
        print("⏳ Please place your card...")

        id, text = self.rfid_reader.read_card()
        
        if id is None:
            print("❌ No card detected")
            return

        print(f"🔑 UID: {id}")

        if self.rfid_reader.is_authorized(id):
            self.open_door()
        else:
            self.access_denied()