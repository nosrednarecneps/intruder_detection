from services.env_manager import EnvManager

class BaseManager:
	def __init__(self):
		self.env_manager = EnvManager()
