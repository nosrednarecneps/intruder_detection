from datetime import datetime
from services.env_manager import EnvManager

class TimeoutForDetecting():
	def __init__(self):
		self.env_manager = EnvManager()
		
		self.sec = int(self.env_manager.getEnv('SECOND'))
		self.minute = int(self.env_manager.getEnv('MINUTE'))
		self.hour = int(self.env_manager.getEnv('HOUR'))
		self.day = int(self.env_manager.getEnv('DAY'))
		self.month = int(self.env_manager.getEnv('MONTH'))
		self.year = int(self.env_manager.getEnv('YEAR'))
		
		self.setTimeoutToCurrentDate()
	
	def setTimeoutToCurrentDate(self):
		current_time = self.getCurrentDate()
		
		self.env_manager.setEnv('SECOND', current_time.second)
		self.env_manager.setEnv('MINUTE', current_time.minute)
		self.env_manager.setEnv('HOUR', current_time.hour)
		self.env_manager.setEnv('DAY', current_time.day)
		self.env_manager.setEnv('MONTH', current_time.month)
		self.env_manager.setEnv('YEAR', current_time.year)
		
		self.sec = int(self.env_manager.getEnv('SECOND'))
		self.minute = int(self.env_manager.getEnv('MINUTE'))
		self.hour = int(self.env_manager.getEnv('HOUR'))
		self.day = int(self.env_manager.getEnv('DAY'))
		self.month = int(self.env_manager.getEnv('MONTH'))
		self.year = int(self.env_manager.getEnv('YEAR'))
	
	def getCurrentDate(self):
		return datetime.now()
	
	def getTimeoutDate(self):
		return datetime(self.year, self.month, self.day, self.hour, self.minute, self.second)
	
	def getSec(self):
		return self.sec
		
	def getMinute(self):
		return self.minute
		
	def getHour(self):
		return self.hour
	
	def getDay(self):
		return self.day
	
	def getYear(self):
		return self.year
		
	def setSec(self, newSec):
		if isinstance(newSec, int):
			if newSec < 60 or newSec > 0:
				self.sec = newSec
			else:
				print("Invalid second, must be between 1 and 60")
		else:
			print("Invalid value: Not an integer")
		
	def setMinute(self, newMinute):
		if isinstance(newMinute, int):
			if newMinute < 60 or newMinute > 0:
				self.minute = newMinute
			else:
				print("Invalid second, must be between 1 and 60")
		else:
			print("Invalid value: Not an integer")

	def setHour(self, newHour, isAM=None):
		if isinstance(newHour, int):
			if isAM is not None:
				if newHour < 1 or newHour > 12:
					print("Invalid hour, must be between 1 and 12")
				if isAM:
					if newHour == 12:
						self.hour = 0  # 12 AM is midnight (00:00)
					else:
						self.hour = newHour  # AM hour stays as it is
				else:
					if newHour == 12:
						self.hour = newHour  # 12 PM is noon (12:00)
					else:
						self.hour = newHour + 12  # PM hour is 12+ hour
			else:
				self.hour = newHour
		else:
			print("Invalid value: Not an integer")
		
	def setDay(self, newDay):
		if isinstance(newDay, int):
			try:
				datetime(self.getYear(), self.getMonth(), newDay)
				self.day = newDay
			except ValueError as e:
				print(f"ValueError: {e}")
		else:
			print("Invalid value: Not an integer")
		
	def setMonth(self, newMonth):
		if isinstance(newMonth, int):
			if 1 <= newMonth <= 12:
				self.month = newMonth
			else:
				raise ValueError("Invalid month, must be between 1 and 12")
		elif isinstance(newMonth, str):
			try:
				date_month = datetime.strptime(newMonth.title(), "%B")
				self.month = date_month.month
			except ValueError:
				raise ValueError(f"Invalid month name: {newMonth}")
			
		
	def setYear(self, newYear):
		if isinstance(newYear, int):
			self.year = newYear
		else:
			print("Invalid value: Not an integer")

