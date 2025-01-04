from services.distance_manager import DistanceManager
from services.email_setup import EmailSetup
from services.send_email import SendEmail
from services.timeout_for_detecting import TimeoutForDetecting

import time

import asyncio

class Detection(DistanceManager, EmailSetup, TimeoutForDetecting):
    def __init__(self):
        super().__init__()
        self.send_email = SendEmail()
        
        self.checkTime = int(self.env_manager.getEnv('CHECK_TIME'))
        self.scanning = False
        self.bigChangeInDistance = False
        self.timeout = False
        
    def scan(self):
        distance = self.scanDistance()
        if distance < (self.getDefaultDistance() - self.getChangeDistance()):
            self.bigChangeInDistance = True
            print(f"\nBig Change in Distance Detected: {distance}")
    
    def timeoutCheck(self):
        if self.getTimeoutDate() < self.getCurrentDate():
            print("Timeout Reached...")
            self.timeout = True
    
    async def start(self):
        print(f"  Timeout Date: {self.getTimeoutDate()}")
        print(f"  Current Date: {self.getCurrentDate()}")
        self.scanning = True
        self.timeout = False
        self.bigChangeInDistance = False
        while self.scanning:
            self.scan()
            self.timeoutCheck()
            if self.timeout:
                self.scanning = False
            elif self.bigChangeInDistance:
                self.send_email.send_alert(self.email)
                self.scanning = False
                bigChangeInDistance = False
                raise asyncio.CancelledError
            else:
                await asyncio.sleep(self.checkTime)  # Use asyncio.sleep instead of synchronous sleep
                
    def getScanning(self):
        return self.scanning
    
    def stop(self):
        self.scanning = False

        

    
        

			 
		
		
