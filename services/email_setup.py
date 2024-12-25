from dotenv import load_dotenv
import os
from pathlib import Path

from services.send_email import SendEmail

env_path = Path(__file__).resolve().parent.parent / 'config' / 'config.env'

load_dotenv(dotenv_path=env_path)

class EmailSetup():
	def __init__(self):
		self.email = os.getenv('EMAIL')
		self.verified = False
		self.send_email = SendEmail()
		self.verification_code = self.send_email.generate_verification_code()
		
	def generateNewVerificationCode(self):
		self.verification_code = self.send_email.generate_verification_code()

	def getEmail(self):
		return self.email
		
	def setEmail(self, newEmail):
		self.email = newEmail
		self.verified = False
		
	def sendVerification(self, newEmail):
		self.generateNewVerificationCode()
		self.setEmail(newEmail)
		self.send_email.send_verification_code(self.email, self.verification_code)
		
	def verifyAccount(self, verification_code):
		if int(verification_code) == self.verification_code:
			self.verified = True
			print("Verification successful!")
		else:
			print("Verification failed. Incorrect code.")
