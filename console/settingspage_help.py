from console.message import Message

class SettingsHelp(Message):
	def __init__(self):
		super().__init__()
		self.pointer = "--->"

	def message(self):
		message = (
			f"{self.divider}\n"
			f"These commands will:\n"
			f" Distance {self.pointer} Set the scanning distance.\n"
			f" Email {self.pointer} Setup your email for the Emergency Messages.\n"
			f" Timeout {self.divider} Setup the timeout to end scanning. \n"
			f" Back {self.divider} Move back the menu. \n"
			)
		return message
