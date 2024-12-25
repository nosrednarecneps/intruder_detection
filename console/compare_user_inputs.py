from console.home import Home
from console.help import Help
from console.commands import Commands

class CompareUserInputs:
	def __init__(self):
		self.commands = Commands()
		self.home = Home()
		self.help = Help()
		
		self.home_command = self.commands.getHome()
		self.exit_command = self.commands.getExit()
		self.help_command = self.commands.getHelp()
		
	def compareInput(self, user_input, func, alt_func):
		if user_input == self.home_command:
			self.home.start()
		elif user_input == self.help_command:
			self.help.printMessage()
			alt_func
		else:
			func()
