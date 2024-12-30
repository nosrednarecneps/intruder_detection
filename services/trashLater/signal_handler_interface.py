import asyncio
import ast
from abc import ABC, abstractmethod

from services.env_manager import EnvManager

class SignalHandlerInterface(ABC):
    """
    An abstract base class to handle signals with a timeout.
    Child classes must implement the `receive_signal` method.
    """
    def __init__(self):
        self.env_manager = EnvManager()
        self.wait_time = float(self.env_manager.getEnv('WAIT_TIME')) 
        self.signalReceived = False
        
    def getWaitTime(self):
        return self.wait_time
        
    def setWaitTime(self, new_wait_time):
        self.wait_time = env_manager.setEnv('WAIT_TIME', str(new_wait_time))
        self.wait_time = float(env_manager.getEnv('WAIT_TIME'))
        
    def receive_signal(self):
        self.signalReceived = True

    async def timeout(self):
        """
        Waits for a signal for a given timeout period. If no signal is received, 
        it will execute a fallback action.
        """
        try:
            await asyncio.wait_for(self.waiting(), self.wait_time)
            #This doesn't work as it executes the function as opposed to waiting for its execution
        except asyncio.TimeoutError:
            self.execute_fallback_action()
         
    async def waiting(self):
        while self.signalReceived is False:
            await self.waiting_control()
        pass
        
    @abstractmethod
    async def signal_control(self):
        pass

    @abstractmethod
    async def waiting_control(self):
        await asyncio.sleep(1)
        pass
		
    @abstractmethod
    def execute_fallback_action(self):
        """
        Default fallback action that can be executed if the signal isn't received in time.
        This method can be overridden in child classes.
        """
        pass
