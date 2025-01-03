from console.help import Help
from console.commands import Commands
from services.detection import Detection

import sys
from abc import ABC, abstractmethod

class Navigate(ABC):
	def __init__(self):
		self.commands = Commands()
		self.help = Help()
		self.detection = Detection()
		
		self.exit_command = self.commands.getExit()
		self.help_command = self.commands.getHelp()
		self.home_command = self.commands.getHome()
		
		self.detection.setTimeoutToCurrentDate()
		
	@abstractmethod
	async def compareInput(self, user_input):
		await self.sourceCommandCheck(user_input)
			
	async def sourceCommandCheck(self, user_input):
		if user_input == self.home_command:
			self.getHomePage()
		elif user_input == self.help_command:
			self.helpMessage()
		elif user_input == self.exit_command:
			self.exitFunction()
	
	@abstractmethod
	def helpMessage(self):
		pass
		
	@abstractmethod
	def getHomePage(self):
		pass
	
	@abstractmethod
	async def getPage(self):
		pass
		
	def exitFunction(self):
		sys.exit(0)

