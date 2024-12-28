from console.message import Message

class HomepageHelp(Message):
	def __init__(self):
		super().__init__()
		self.pointer = "--->"

	def message(self):
		message = (
			f"{self.divider}\n"
			f"These commands will:\n"
			f" Start {self.pointer} Go to the home page.\n"
			f" Settings {self.pointer} Customize settings for program.\n"
			f"{self.divider}\n"
			)
		return message
		
