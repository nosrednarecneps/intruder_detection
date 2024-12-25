from datetime import datetime


env_path = Path(__file__).resolve().parent.parent / 'config' / 'config.env'
load_dotenv(dotenv_path=env_path)

class TimeoutForDetecting():
	def __init__(self):
		current_time = datetime.now()
		self.sec = current_time.second
		self.minute = current_time.minute
		self.hour = current_time.hour
		self.day = current_time.day
		self.month = current_time.month
		self.year = current_time.year
	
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
		self.sec = newSec
		
	def setMinute(self, newMinute):
		self.minute = newMinute

	def setHour(self, newHour, isAM=None):
		if isAM is not None:
			if newHour < 1 or newHour > 12:
				raise ValueError("Invalid hour, must be between 1 and 12")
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
		
	def setDay(self, newDay):
		self.day = newDay
		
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
		self.year = newYear
		
