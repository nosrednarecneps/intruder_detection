from console.navigate import Navigate
from console.settingspage_help import SettingsHelp 
from services.distance_manager import DistanceManager

class Settings(Navigate):
	def __init__(self):		
		self.settings_help = SettingsHelp()
		self.distance_command = "distance"
		self.login_command = "login"
		self.timeout_command = "timeout"
		self.back_command = "back"
		self.is_homepage = False
		self.go_back = False
		super().__init__()
		
	def compareInput(self, user_input):
		self.sourceCommandCheck(user_input)
		if user_input == self.distance_command:
			self.setupDistance()
		elif user_input == self.login_command:
			self.login()
		elif user_input == self.timeout_command:
			self.setupTimeout()
			
	def getHomePage(self):
		self.is_homepage = True
		
	def getPage(self):
		self.is_homepage = False
		display_screen = True
		while not self.is_homepage:
			self.helpMessage(display_screen)
			user_command = (input("Enter command: ")).lower()
			self.compareInput(user_command)
			display_screen = False
			
	def helpMessage(self, isTrue=True):
		if isTrue:
			self.settings_help.printMessage()
			self.help.printMessage()
			
	def setupDistance(self):
		self.detection.setDefaultDistance(self.detection.scanDistance())
	
	def login(self):
		self.go_back = False
		while go_back is False:
			print(f"Current email: {self.detection.getEmail}")
			user_command = (input("Enter email: ")).lower()
			if user_command == 'back':
				self.go_back = True
			else:
				try:
					self.verify()
				except ValueError:
					break
				
	def verify(self):
		while go_back is False:
			self.detection.email_setup()
			user_code = (input("Enter verification code: "))
			if user_command == 'back':
				self.go_back = True
			else:
				verifyAccount(user_code)
				
	def setupTimeout(self):
		pass
		
		
