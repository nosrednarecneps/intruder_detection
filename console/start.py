import asyncio
import aioconsole

from console.navigate import Navigate
from console.help import Help
from console.startpage_help import StartpageHelp
from services.detection import Detection

class Start(Navigate):
	def __init__(self):
		self.detection = Detection()
		self.startpage_help = StartpageHelp()
		self.stop_command = "stop"
		self.start_command = "start"
		self.is_scanning = False
		self.is_homepage = False
		super().__init__()
		
	async def compareInput(self, user_input):
		await self.sourceCommandCheck(user_input)
		if user_input == self.start_command:
			self.is_scanning = True
			await self.startDetection()
			
	async def getHomePage(self):
		self.is_homepage = True
			
	async def getPage(self):
		self.is_homepage = False
		display_screen = True
		while not self.is_homepage:
			self.helpMessage(display_screen)
			user_command = (await aioconsole.ainput("Enter command: ")).lower()
			await self.compareInput(user_command)
			display_screen = False
		
	async def startDetection(self):
		if self.is_scanning:
			detection_task = asyncio.create_task(self.detection.start())
			stop_detection_task = asyncio.create_task(self.stopDetectionInput(detection_task))
			await stop_detection_task
			try:
				await detection_task
			except asyncio.CancelledError:
				print("Detection task was cancelled.")
			
	async def stopDetectionInput(self, task):
		while self.is_scanning:
			user_input = (await aioconsole.ainput("Type 'Stop' to end detection: ")).lower()
			if user_input == self.stop_command:
				task.cancel()
				self.is_scanning = False
				break
	
	def helpMessage(self, isTrue=True):
		if isTrue:
			self.startpage_help.printMessage()
			self.help.printMessage()
		
