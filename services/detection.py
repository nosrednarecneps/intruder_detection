from dotenv import load_dotenv
import os
from pathlib import Path

from components.pin_number import PinNumber
from services.component_control import ComponentControl

import asyncio

class Detection(ComponentControl):
    def __init__(self, wait_time: int, interval: float, buzzer_delay: float, beeps_per_interval: int, defaultDistance: float, distanceChange: float, checkTime: float):
        super().__init__(wait_time, interval, buzzer_delay, beeps_per_interval)
        
        self.defaultDistance = defaultDistance
        self.distanceChange = distanceChange
        self.checkTime = checkTime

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

			 
		
		
