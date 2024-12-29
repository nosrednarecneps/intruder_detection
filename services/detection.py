from components.pin_number import PinNumber
from services.component_control import ComponentControl
from services.set_distance import SetDistance

import asyncio

class Detection(ComponentControl):
    def __init__(self, wait_time: int, interval: float, buzzer_delay: float, beeps_per_interval: int, defaultDistance: float, distanceChange: float, checkTime: float):
        super().__init__(wait_time=10, interval=0.9, buzzer_delay=0.2, beeps_per_interval=2)
        
        self.set_distance = SetDistance()
        
        self.defaultDistance = 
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
        
    def setDefaultDistance():
        

			 
		
		
