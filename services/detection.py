from dotenv import load_dotenv
import os
from pathlib import Path

from components.ultrasonic_sensor import UltrasonicSensor
from components.pin_number import PinNumber
from services.component_control import ComponentControl

import asyncio

env_path = Path(__file__).resolve().parent.parent / 'config' / 'config.env'

load_dotenv(dotenv_path=env_path)

class Detection(ComponentControl):
    def __init__(self, wait_time: int, interval: float, buzzer_delay: float, beeps_per_interval: int, defaultDistance: float, distanceChange: float, checkTime: float):
        # Initialize the parent class (ComponentControl) with necessary parameters
        super().__init__(wait_time, interval, buzzer_delay, beeps_per_interval)
        
        self.defaultDistance = defaultDistance
        self.distanceChange = distanceChange
        self.checkTime = checkTime
        
        self.echo_pin = PinNumber(int(os.getenv('ECHO_PIN')))
        self.trig_pin = PinNumber(int(os.getenv('TRIG_PIN')))
        
        self.sensor = UltrasonicSensor(self.trig_pin, self.echo_pin)
        self.scanning = False
        self.bigChangeInDistance = False
        
    def scan(self):
        distance = self.sensor.measure_distance()
        if distance > (self.defaultDistance + self.distanceChange) or distance < (self.defaultDistance - self.distanceChange):
            self.bigChangeInDistance = True
    
    async def start(self):
        self.scanning = True
        while self.scanning:
            self.scan()
            if self.bigChangeInDistance:
                await self.timeout()  # Use the timeout method from ComponentControl
                self.scanning = False
            else:
                await asyncio.sleep(self.checkTime)  # Use asyncio.sleep instead of synchronous sleep
    
    def stop(self):
        self.scanning = False

			 
		
		
