from dotenv import load_dotenv
import os
from pathlib import Path

from components.pin_number import PinNumber
from components.ultrasonic_sensor import UltrasonicSensor

env_path = Path(__file__).resolve().parent.parent / 'config' / 'config.env'

load_dotenv(dotenv_path=env_path)

class SetDistance:
	def __init__(self, default_distance=10.0):
		self._default_distance = default_distance
		
		
		self.trig_pin = PinNumber(int(os.getenv('TRIG_PIN')))
		self.echo_pin = PinNumber(int(os.getenv('ECHO_PIN')))
		
		self.sensor = UltrasonicSensor(self.trig_pin, self.echo_pin)
		
	def scan_distance(self):
		distance = self.sensor.measure_distance()
		if distance < 0:
			raise ValueError("Scan failed, got a negative value")
		self._default_distance = distance
		print(f"Default distance by scan: {self._default_distance}")
		
	def custom_distance(self, distance):
		distance = float(distance)
		if distance < 0:
			raise ValueError("Distance cannot be negative")
		self._default_distance = distance
		print(f"Default distance by customization: {self._default_distance}")
	
	def get_default_distance(self):
		return self._default_distance
