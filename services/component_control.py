from dotenv import load_dotenv
import os
from pathlib import Path

from components.led import LED
from components.passive_buzzer import PassiveBuzzer
from components.ultrasonic_sensor import UltrasonicSensor
from components.pin_number import PinNumber

import asyncio
from services.signal_handler_interface import SignalHandlerInterface
from services.repeat_task import RepeatTask

# Adjust path to point to the config folder (one level up, then into the config directory)
env_path = Path(__file__).resolve().parent.parent / 'config' / 'config.env'

# Load the environment variables from the specified .env file
load_dotenv(dotenv_path=env_path)

class ComponentControl(SignalHandlerInterface):
	def __init__(self, wait_time: int, interval: float, buzzer_delay: float, beeps_per_interval: int):
		super().__init__(wait_time)
		self.buzzer_delay = buzzer_delay
		self.interval = interval
		self.beeps_per_interval = beeps_per_interval
		
		self.echo_pin = PinNumber(int(os.getenv('ECHO_PIN')))
		self.buzzer_pin = PinNumber(int(os.getenv('BUZZER_PIN')))
		self.trig_pin = PinNumber(int(os.getenv('TRIG_PIN')))
		self.led_pin = PinNumber(int(os.getenv('LED_PIN')))
		
		self.sensor = UltrasonicSensor(self.trig_pin, self.echo_pin)
		self.buzzer = PassiveBuzzer(self.buzzer_pin, frequency=100)
		self.led = LED(self.led_pin)
		
	async def waiting_control(self):
		self.led.turn_on()
		await self.buzzer_beeping()
		
	async def play_beeps(self):
		for i in range(self.beeps_per_interval):
			self.buzzer.setFrequency(200)
			self.buzzer.start()
			await asyncio.sleep(self.buzzer_delay)
			self.buzzer.stop()
			if i < self.beeps_per_interval:
				await asyncio.sleep(self.buzzer_delay)
		
	async def buzzer_beeping(self):
		await self.play_beeps()
		await asyncio.sleep(self.interval)
		
	async def led_blinking(self):
		self.led.toggle()
		await asyncio.sleep(self.interval)

	def execute_fallback_action(self):
		self.led.turn_on()
		self.buzzer.setFrequency(500)
		self.buzzer.start()
		print("Signal was not received")
		
	async def signal_control(self):
		self.led.turn_off()
		self.buzzer.stop()
		print("Received signal")
		
		
		
