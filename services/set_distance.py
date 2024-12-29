from components.pin_number import PinNumber
from components.ultrasonic_sensor import UltrasonicSensor

from services.env_manager import EnvManager

class SetDistance:
	def __init__(self):
		self.env_manager = EnvManager()
		self.default_distance = float(self.env_manager.getEnv('DEFAULT_DISTANCE'))
		self.change_distance = float(self.env_manager.getEnv('DISTANCE_CHANGE'))
		
		self.trig_pin = PinNumber(int(self.env_manager.getEnv('TRIG_PIN')))
		self.echo_pin = PinNumber(int(self.env_manager.getEnv('ECHO_PIN')))
		
		self.sensor = UltrasonicSensor(self.trig_pin, self.echo_pin)
		
	def scan_distance(self):
		return self.sensor.measure_distance()
	
	def get_default_distance(self):
		return self.default_distance
		
	def get_change_distance(self):
		return self.change_distance
		
	def set_default_distance(self, distance):
		if distance < 0:
			raise ValueError("Distance cannot be negative")
		self.env_manager.setEnv('DEFAULT_DISTANCE', str(distance))
		self.default_distance = float(self.env_manager.getEnv('DEFAULT_DISTANCE'))
		print(f"New distance: {self.default_distance}")
		
	def set_change_distance(self, distance):
		if distance < 0:
			raise ValueError("Distance cannot be negative")
		self.env_manager.setEnv('CHANGE_DISTANCE', str(distance))
		self.change_distance = float(self.env_manager.getEnv('CHANGE_DISTANCE'))
		print(f"New change distance: {self.change_distance}")
		
