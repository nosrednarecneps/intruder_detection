from console.message import Message

class StartpageHelp(Message):
	def __init__(self):
		super().__init__()
		self.pointer = "--->"

	def message(self):
		message = (
			f"{self.divider}\n"
			f"These commands will:\n"
			f" Start {self.pointer} Start the program.\n"
			f" Stop {self.pointer} Pause the program.\n"
			f"{self.divider}\n"
			)
		return message
