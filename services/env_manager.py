import os
from dotenv import load_dotenv
from pathlib import Path

class EnvManager:
	def __init__(self, file_name=None):
		self.env_file_path = file_name
		if file_name is None:
			self.env_file_path = Path(__file__).resolve().parent.parent / 'config' / 'config.env'
		else:
			self.env_file_path = Path(__file__).resolve().parent.parent / 'config' / file_name
		load_dotenv(dotenv_path=self.env_file_path)
	
	def getEnv(self, key):
		value = os.getenv(key)  # Assuming you're using `os.getenv` or some other method
		if value is None:
			raise ValueError(f"Environment variable {key} not set!")
		return value
		
	def setEnv(self, key, value):
		with open(self.env_file_path, 'r') as file:
			lines = file.readlines()
			
		updated = False
		for i, line in enumerate(lines):
			if line.startswith(f'{key}'):
				lines[i] = f'{key}={value}\n'  # Update the value for the given key
				updated = True
				break

		if not updated:
			lines.append(f'{key}={value}\n')
			
		with open(self.env_file_path, 'w') as file:
			file.writelines(lines)
			
		self.reloadEnv()
			
	def removeEnv(self, key):
		with open(self.env_file_path, 'r') as file:
			lines = file.readlines()
			
		lines = [line for line in lines if not line.startswith(f'{key}=')]
		
		with open(self.env_file_path, 'w') as file:
			file.writelines(lines)
		
		self.reloadEnv()
			
	def reloadEnv(self):
		load_dotenv(dotenv_path=self.env_file_path, override=True)

	def listVariables(self):
		with open(self.env_file_path, 'r') as file:
			lines = file.readlines()
		return [line.strip() for line in lines if '=' in line]
