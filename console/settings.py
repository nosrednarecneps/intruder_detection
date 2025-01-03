from console.navigate import Navigate
from console.settingspage_help import SettingsHelp 

import asyncio
import aioconsole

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
		
	async def compareInput(self, user_input):
		await self.sourceCommandCheck(user_input)
		if user_input == self.distance_command:
			self.setupDistance()
		elif user_input == self.login_command:
			await self.login()
		elif user_input == self.timeout_command:
			await self.setupTimeout()
			
	def getHomePage(self):
		self.is_homepage = True
		
	async def getPage(self):
		self.is_homepage = False
		display_screen = True
		while not self.is_homepage:
			self.helpMessage(display_screen)
			user_command = (await aioconsole.ainput("Enter command: ")).lower()
			await self.compareInput(user_command)
			display_screen = False
			
	def helpMessage(self, isTrue=True):
		if isTrue:
			self.settings_help.printMessage()
			self.help.printMessage()
			
	def setupDistance(self):
		self.detection.setDefaultDistance(self.detection.scanDistance())
	
	async def login(self):
		self.go_back = False
		while self.go_back is False:
			print(f"Current email: {self.detection.getEmail()}")
			user_command = (await aioconsole.ainput("Enter email: ")).lower()
			if user_command == 'back':
				self.go_back = True
			else:
				self.detection.sendVerification(user_command)
				await self.verify(user_command)
				
	async def verify(self, email):
		while self.go_back is False:
			user_command = (await aioconsole.ainput("Enter verification code: ")).lower()
			if user_command == 'back':
				self.go_back = True
			else:
				self.detection.verifyAccount(user_command)
				self.go_back = True
				
	async def setupTimeout(self):
		print(f"Current timeout: {self.detection.getTimeoutDate(True)}")
		print(" - To keep the time, simply [enter]")
		self.go_back = False
		await self.setYear()
		await self.setMonth()
		
	async def setYear(self):
		is_time_set = False
		while self.go_back is False and is_time_set is False:
			user_command = (await aioconsole.ainput("Enter Year: ")).lower()
			if user_command == 'back':
				self.go_back = True
			else:
				if user_command == "":
					is_time_set = True
				else:
					current_date = self.detection.getCurrentDate()
					current_year = self.detection.getYear(current_date)
					if current_year > int(user_command):
						print("Year cannot be less than current time")
					else:
						self.detection.setYear(int(user_command))
						is_time_set = True
					
	async def setMonth(self):
		is_time_set = False
		while self.go_back is False and is_time_set is False:
			user_command = (await aioconsole.ainput("Enter Month: ")).lower()
			if user_command == 'back':
				self.go_back = True
			else:
				if user_command == "":
					is_time_set = True
				else:
					current_date = self.detection.getCurrentDate()
					current_month = self.detection.getMonth(current_date)
					if current_month > int(user_command):
						print("Month cannot be less than current time")
					else:
						self.detection.setMonth(int(user_command))
						is_time_set = True
					
		
		
		
