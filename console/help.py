from console.commands import Commands

class Help:
	def __init__(self):
		self.commands = Commands()
		self.home_command = self.commands.getHome()
		self.exit_command = self.commands.getExit()
		self.help_command = self.commands.getHelp()
		self.divider = "-" * 30
		self.pointer = ":"
		self.message = (
			f"{self.divider}\n"
			f"Here are some commands you can use:\n"
			f" {self.home_command} {self.pointer} Go to the home page.\n"
			f" {self.exit_command} {self.pointer} Exit the program.\n"
			f" {self.help_command} {self.pointer} Get helpful information.\n"
			f"{self.divider}\n"
)
	def getMessage(self):
		return self.message
		
	def printMessage(self):
		print(self.message)

