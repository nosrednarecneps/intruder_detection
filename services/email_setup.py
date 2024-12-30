import ast

from services.send_email import SendEmail
from services.env_manager import EnvManager

class EmailSetup():
	def __init__(self):
		self.env_manager = EnvManager()
		self.email = self.env_manager.getEnv('EMAIL')
		self.verified = ast.literal_eval(self.env_manager.getEnv('VERIFIED'))
		self.send_email = SendEmail()
		self.verification_code = self.send_email.generate_verification_code()
		
	def generateNewVerificationCode(self):
		self.verification_code = self.send_email.generate_verification_code()

	def getEmail(self):
		if self.verified:
			return self.email
		else:
			raise ValueError("Email is not verified")
		
	def setEmail(self, newEmail):
		self.env_manager.setEnv('EMAIL', newEmail)
		self.env_manager.setEnv('VERIFIED', 'False')
		self.email = self.env_manager.getEnv('EMAIL')
		self.verified = ast.literal_eval(self.env_manager.getEnv('VERIFIED'))
		
	def sendVerification(self, newEmail):
		self.generateNewVerificationCode()
		self.setEmail(newEmail)
		self.send_email.send_verification_code(self.email, self.verification_code)
		
	def verifyAccount(self, verification_code):
		if int(verification_code) == self.verification_code:
			self.env_manager.setEnv('VERIFIED', 'True')
			self.verified = ast.literal_eval(self.env_manager.getEnv('VERIFIED'))
			print("Verification successful!")
		else:
			print("Verification failed. Incorrect code.")
