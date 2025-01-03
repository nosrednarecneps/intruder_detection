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
		await self.setDay()
		await self.setHour()
		await self.setMinute()
		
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
					self.detection.setMonth(int(user_command))
					is_time_set = True
						
	async def setDay(self):
		is_time_set = False
		while self.go_back is False and is_time_set is False:
			user_command = (await aioconsole.ainput("Enter Day: ")).lower()
			if user_command == 'back':
				self.go_back = True
			else:
				if user_command == "":
					is_time_set = True
				else:
					self.detection.setDay(int(user_command))
					is_time_set = True
					
	async def setHour(self):
		is_time_set = False
		while self.go_back is False and is_time_set is False:
			user_command = (await aioconsole.ainput("'Military' or 'Regular' hour format?: ")).lower()
			if user_command == 'back':
				self.go_back = True
			elif user_command == "":
				is_time_set = True					
			else:
				user_command_two = (await aioconsole.ainput("Enter Hour: ")).lower()
				if user_command_two == 'back':
					self.go_back = True
				elif user_command_two == "":
						is_time_set = True
				else:
					if user_command == 'military':
						self.detection.setHour(int(user_command_two))
						is_time_set = True
					else:
						user_command_three = (await aioconsole.ainput("AM or PM?: ")).lower()
						if user_command_three == 'back':
							self.go_back = True				
						elif user_command_three == '':
							self.is_time_set = True				
						elif user_command_three == 'am':
							self.detection.setHour(int(user_command_two), True)
							is_time_set = True
						elif user_command_three == 'pm':
							self.detection.setHour(int(user_command_two), False)
							is_time_set = True
									
					
	async def setMinute(self):
		is_time_set = False
		while self.go_back is False and is_time_set is False:
			user_command = (await aioconsole.ainput("Enter Minute: ")).lower()
			if user_command == 'back':
				self.go_back = True
			else:
				if user_command == "":
					is_time_set = True
				else:
					self.detection.setMinute(int(user_command))
					is_time_set = True
					
		
		
		
