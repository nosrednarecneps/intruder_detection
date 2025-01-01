class Commands():
	def __init__(self):
		self.home_command = "--home"
		self.exit_command = "--exit"
		self.help_command = "--help"

	def getHome(self):
		return self.home_command
		
	def getExit(self):
		return self.exit_command
		
	def getHelp(self):
		return self.help_command
