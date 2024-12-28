from console.commands import Commands
from console.message import Message

class Help(Message):
	def __init__(self):	
		self.commands = Commands()
		self.home_command = self.commands.getHome()
		self.exit_command = self.commands.getExit()
		self.help_command = self.commands.getHelp()
		super().__init__()	
		
	def message(self):
		message = (
			f"{self.divider}\n"
			f"Here are some additional helpful commands you can use:\n"
			f" {self.home_command} {self.pointer} Go to the home page.\n"
			f" {self.exit_command} {self.pointer} Exit the program.\n"
			f" {self.help_command} {self.pointer} Get helpful information.\n"
			f"{self.divider}\n"
			)
		return message
		
