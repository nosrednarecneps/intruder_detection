from console.commands import Commands

from abc import ABC, abstractmethod

class Message(ABC):
	def __init__(self):
		self.divider = "-" * 30
		self.pointer = ":"
		self.commands = Commands()
		self.message = self.message()
	
	def getMessage(self):
		return self.message
		
	def printMessage(self):
		print(self.message)
		
	@abstractmethod
	def message(self):
		return "No customized message"
