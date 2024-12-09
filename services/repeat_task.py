import asyncio
from abc import ABC, abstractmethod

class RepeatTask(ABC):
	def __init__(self, interval: float):
		self.interval = interval  # Time interval in seconds between each repetition
		self.running = True  # Flag to control the loop
	
	@abstractmethod
	async def repeat_task(self):
		pass

	async def stop(self):
		# Set the flag to False to stop the loop
		self.running = False

	async def start(self):
		# Start the repeat_task asynchronously
		await asyncio.gather(self.repeat_task())  # Use asyncio.gather if you have multiple tasks


