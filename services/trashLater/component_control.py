from components.led import LED
from components.passive_buzzer import PassiveBuzzer
from components.pin_number import PinNumber

from services.env_manager import EnvManager

import asyncio
from services.signal_handler_interface import SignalHandlerInterface

class ComponentControl(SignalHandlerInterface):
	#get rid of __init__ parameters in place of getters and setters
	def __init__(self):
		super().__init__()
		
		self.buzzer_delay = float(self.env_manager.getEnv('BUZZER_DELAY'))
		self.interval = float(self.env_manager.getEnv('INTERVAL'))
		self.beeps_per_interval = int(self.env_manager.getEnv('BEEPS_PER_INTERVAL'))
		
		self.buzzer_pin = PinNumber(int(self.env_manager.getEnv('BUZZER_PIN')))
		self.led_pin = PinNumber(int(self.env_manager.getEnv('LED_PIN')))
		
		self.frequency = int(self.env_manager.getEnv('FREQUENCY'))
		
		self.buzzer = PassiveBuzzer(self.buzzer_pin, self.frequency)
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
		
		
		
