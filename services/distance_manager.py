from components.pin_number import PinNumber
from components.ultrasonic_sensor import UltrasonicSensor
from services.env_manager import EnvManager

from services.base_manager import BaseManager

class DistanceManager(BaseManager):
	def __init__(self):
		super().__init__()
		self.trig_pin = PinNumber(int(self.env_manager.getEnv('TRIG_PIN')))
		self.echo_pin = PinNumber(int(self.env_manager.getEnv('ECHO_PIN')))
		
		self.sensor = UltrasonicSensor(self.trig_pin, self.echo_pin)
		
		self.default_distance = float(self.env_manager.getEnv('DEFAULT_DISTANCE'))
		self.change_distance = float(self.env_manager.getEnv('CHANGE_DISTANCE'))
		
	def scanDistance(self):
		return self.sensor.measure_distance()
	
	def getDefaultDistance(self, from_env=True):
		if from_env:
			return float(self.env_manager.getEnv('DEFAULT_DISTANCE'))
		else:
			return self.default_distance
		
	def getChangeDistance(self, from_env=True):
		if from_env:
			return float(self.env_manager.getEnv('CHANGE_DISTANCE'))
		else:
			return self.change_distance
		
	def setDefaultDistance(self, distance):
		if distance < 0:
			raise ValueError("Distance cannot be negative")
		self.env_manager.setEnv('DEFAULT_DISTANCE', str(distance))
		self.default_distance = float(self.env_manager.getEnv('DEFAULT_DISTANCE'))
		print(f"New distance: {self.default_distance}")
		
	def setChangeDistance(self, distance):
		if distance < 0:
			raise ValueError("Distance cannot be negative")
		self.env_manager.setEnv('CHANGE_DISTANCE', str(distance))
		self.change_distance = float(self.env_manager.getEnv('CHANGE_DISTANCE'))
		print(f"New change distance: {self.change_distance}")
		



		
