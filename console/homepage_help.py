from console.message import Message

class HomepageHelp(Message):
	def __init__(self):
		super().__init__()
		self.pointer = "--->"

	def message(self):
		message = (
			f"{self.divider}\n"
			f"These commands will:\n"
			f" Start {self.pointer} Start the program.\n"
			f" Settings {self.pointer} Customize settings for program."
			)
		return message
		
