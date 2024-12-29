from console.navigate import Navigate
from console.help import Help
from console.homepage_help import HomepageHelp
from console.settings import Settings


class Home(Navigate):
	def __init__(self):
		self.homepage_help = HomepageHelp()
		
		
		
		#self.settings = Settings()
		
		
		
		self.start_command = "start"
		self.settings_command = "settings"
		super().__init__()
	
	def helpMessage(self, isTrue=True):
		if isTrue:
			self.homepage_help.printMessage()
			self.help.printMessage()
	
	def getPage(self):
		display_screen = True
		while True:
			self.helpMessage(display_screen)
			user_command = input("Enter command: ").lower()
			self.compareInput(user_command)
			if user_command == self.exit_command:
				break
			display_screen = False
		
	def compareInput(self, user_input):
		self.sourceCommandCheck(user_input)
		if user_input == self.start_command:
			print("Start function...")
		elif user_input == self.settings_command:
			print("Settings function...")
		else:
			pass

