import asyncio
import aioconsole

from console.navigate import Navigate
from console.help import Help
from console.homepage_help import HomepageHelp
from console.start import Start
from console.settings import Settings


class Home(Navigate):
	def __init__(self):
		self.homepage_help = HomepageHelp()
		self.start = Start()
		self.settings = Settings()
		self.start_command = "start"
		self.settings_command = "settings"
		super().__init__()
	
	def helpMessage(self, isTrue=True):
		if isTrue:
			self.homepage_help.printMessage()
			self.help.printMessage()
	
	async def getHomePage(self):
		pass
	
	async def getPage(self):
		display_screen = True
		while True:
			self.helpMessage(display_screen)
			user_command = (await aioconsole.ainput("Enter command: ")).lower()
			await self.compareInput(user_command)
			display_screen = False
		
	async def compareInput(self, user_input):
		await self.sourceCommandCheck(user_input)
		if user_input == self.start_command:
			await self.start.getPage()
			await asyncio.sleep(0.1)
		elif user_input == self.settings_command:
			await self.settings.getPage()
			await asyncio.sleep(0.1)

