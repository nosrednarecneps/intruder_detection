from console.help import Help
from console.commands import Commands

import sys
from abc import ABC, abstractmethod

class Navigate(ABC):
	def __init__(self):
		self.commands = Commands()
		self.help = Help()
		
		self.exit_command = self.commands.getExit()
		self.help_command = self.commands.getHelp()
		self.home_command = self.commands.getHome()
		
	@abstractmethod
	def compareInput(self, user_input):
		self.sourceCommandCheck(user_input)
			
	def sourceCommandCheck(self, user_input):
		if user_input == self.home_command:
			self.getPage()
		elif user_input == self.help_command:
			self.helpMessage()
		elif user_input == self.exit_command:
			self.exitFunction()
	
	@abstractmethod
	def helpMessage(self):
		pass
	
	@abstractmethod
	def getPage(self):
		pass
		
	def exitFunction(self):
		sys.exit(0)

