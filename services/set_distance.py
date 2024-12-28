from components.pin_number import PinNumber
from components.ultrasonic_sensor import UltrasonicSensor

from services.env_manager import EnvManager

class SetDistance:
	def __init__(self):
		self.env_manager = EnvManager()
		self._default_distance = self.env_manager.getEnv('DEFAULT_DISTANCE')
		
		self.trig_pin = PinNumber(int(self.env_manager.getEnv('TRIG_PIN')))
		self.echo_pin = PinNumber(int(self.env_manager.getEnv('ECHO_PIN')))
		
		self.sensor = UltrasonicSensor(self.trig_pin, self.echo_pin)
		
	def scan_distance(self):
		distance = self.sensor.measure_distance()
		if distance < 0:
			raise ValueError("Scan failed, got a negative value")
		self.env_manager.setEnv('DEFAULT_DISTANCE', f'{distance}')
		self._default_distance = self.env_manager.getEnv('DEFAULT_DISTANCE')
		print(f"Default distance by scan: {self._default_distance}")
		
	def custom_distance(self, distance):
		distance = float(distance)
		if distance < 0:
			raise ValueError("Distance cannot be negative")
		self.env_manager.setEnv('DEFAULT_DISTANCE', f'{distance}')
		self._default_distance = self.env_manager.getEnv('DEFAULT_DISTANCE')
		print(f"Default distance by customization: {self._default_distance}")
	
	def get_default_distance(self):
		return self._default_distance
