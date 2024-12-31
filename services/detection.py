from services.distance_manager import DistanceManager
from services.email_setup import EmailSetup
from services.send_email import SendEmail

import time

import asyncio

class Detection(DistanceManager):
    def __init__(self):
        super().__init__()
        self.send_email = SendEmail()
        self.email_setup = EmailSetup()
        
        self.email = self.email_setup.getEmail()
        self.checkTime = int(self.env_manager.getEnv('CHECK_TIME'))
        self.scanning = False
        self.bigChangeInDistance = False
        
    def scan(self):
        distance = self.scanDistance()
        if distance > (self.default_distance + self.change_distance) or distance < (self.default_distance - self.change_distance):
            self.bigChangeInDistance = True
    
    async def start(self):
        self.scanning = True
        while self.scanning:
            self.scan()
            if self.bigChangeInDistance:
                await self.send_email.send_alert(self.email)
                self.scanning = False
            else:
                await asyncio.sleep(self.checkTime)  # Use asyncio.sleep instead of synchronous sleep
                
                
                
    def getScanning(self):
        return self.scanning
    
    def stop(self):
        self.scanning = False
        

    
        

			 
		
		
