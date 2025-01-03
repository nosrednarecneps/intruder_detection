from datetime import datetime
from services.base_manager import BaseManager

class TimeoutForDetecting(BaseManager):
	def __init__(self):
		super().__init__()
		
		self.sec = int(self.env_manager.getEnv('SECOND'))
		self.minute = int(self.env_manager.getEnv('MINUTE'))
		self.hour = int(self.env_manager.getEnv('HOUR'))
		self.day = int(self.env_manager.getEnv('DAY'))
		self.month = int(self.env_manager.getEnv('MONTH'))
		self.year = int(self.env_manager.getEnv('YEAR'))
	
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
	
	def getCurrentDate(self, as_string=False):
		date = datetime.now()
		if as_string:
			return date.strftime("%Y-%m-%d %H:%M")
		else:
			return date
	
	def getTimeoutDate(self, as_string=False):
		date = datetime(self.year, self.month, self.day, self.hour, self.minute, self.sec)
		if as_string:
			return date.strftime("%Y-%m-%d %H:%M")
		else:
			return date
	
	def getSec(self, date):
		if not isinstance(date, datetime):
			raise ValueError("The 'date' parameter must be a datetime object.")
		else:
			return date.second
			
	def getMin(self, date):
		if not isinstance(date, datetime):
			raise ValueError("The 'date' parameter must be a datetime object.")
		else:
			return date.minute
			
	def getHour(self, date):
		if not isinstance(date, datetime):
			raise ValueError("The 'date' parameter must be a datetime object.")
		else:
			return date.hour
			
	def getDay(self, date):
		if not isinstance(date, datetime):
			raise ValueError("The 'date' parameter must be a datetime object.")
		else:
			return date.day
			
	def getMonth(self, date):
		if not isinstance(date, datetime):
			raise ValueError("The 'date' parameter must be a datetime object.")
		else:
			return date.month
			
	def getYear(self, date):
		if not isinstance(date, datetime):
			raise ValueError("The 'date' parameter must be a datetime object.")
		else:
			return date.year
		
	def setSec(self, newSec):
		if isinstance(newSec, int):
			if newSec < 60 or newSec >= 0:
				self.env_manager.setEnv('SECOND', str(newSec))
				self.sec = int(self.env_manager.getEnv('SECOND'))		
			else:
				print("Invalid second, must be between 1 and 60")
		else:
			print("Invalid value: Not an integer")
		
	def setMinute(self, newMinute):
		if isinstance(newMinute, int):
			if newMinute < 60 or newMinute >= 0:
				self.env_manager.setEnv('MINUTE', str(newMinute))
				self.minute = int(self.env_manager.getEnv('MINUTE'))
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
						hour = 0  # 12 AM is midnight (00:00)
					else:
						hour = newHour  # AM hour stays as it is
					self.env_manager.setEnv('HOUR', str(hour))
					self.hour = int(self.env_manager.getEnv('HOUR'))
				else:
					if newHour == 12:
						hour = newHour  # 12 PM is noon (12:00)
					else:
						hour = newHour + 12  # PM hour is 12+ hour
					self.env_manager.setEnv('HOUR', str(hour))
					self.hour = int(self.env_manager.getEnv('HOUR'))
			else:
				hour = newHour
				self.env_manager.setEnv('HOUR', str(hour))
				self.hour = int(self.env_manager.getEnv('HOUR'))
		else:
			print("Invalid value: Not an integer")
		
	def setDay(self, newDay):
		if isinstance(newDay, int):
			try:
				datetime(self.getYear(), self.getMonth(), newDay)
				self.env_manager.setEnv('DAY', str(newDay))
				self.day = int(self.env_manager.getEnv('DAY'))
			except ValueError as e:
				print(f"ValueError: {e}")
		else:
			print("Invalid value: Not an integer")
		
	def setMonth(self, newMonth):
		if isinstance(newMonth, int):
			if 1 <= newMonth <= 12:
				self.month = newMonth
				self.env_manager.setEnv('MONTH', str(newMonth))
				self.month = int(self.env_manager.getEnv('MONTH'))
			else:
				print("Invalid month, must be between 1 and 12")
		elif isinstance(newMonth, str):
			try:
				date_month = datetime.strptime(newMonth.title(), "%B")
				_newMonth = date_month.month
				self.env_manager.setEnv('MONTH', str(_newMonth))
				self.month = int(self.env_manager.getEnv('MONTH'))
			except ValueError:
				print(f"Invalid month name: {newMonth}")
			
		
	def setYear(self, newYear):
		if isinstance(newYear, int):
			self.env_manager.setEnv('YEAR', str(newYear))
			self.year = int(self.env_manager.getEnv('YEAR'))
		else:
			print("Invalid value: Not an integer")

