from dotenv import load_dotenv
import os
from pathlib import Path

env_path = Path(__file__).resolve().parent.parent / 'config' / 'commands.env'

load_dotenv(dotenv_path=env_path)

class Commands():
	def __init__(self):
		self.home_command = os.getenv("HOMEPAGE")
		self.exit_command = os.getenv("EXIT")
		self.help_command = os.getenv("HELP")

	def getHome(self):
		return self.home_command
		
	def getExit(self):
		return self.exit_command
		
	def getHelp(self):
		return self.help_command
