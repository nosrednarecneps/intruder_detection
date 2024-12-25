from dotenv import load_dotenv
import os
from pathlib import Path

import smtplib
import random

env_path = Path(__file__).resolve().parent.parent / 'config' / 'config.env'

load_dotenv(dotenv_path=env_path)

class SendEmail:
	def __init__(self):
		self.server_email = os.getenv('SERVER_EMAIL')
		self.password = os.getenv('PASSWORD')
	
	def generate_verification_code(self):
		return random.randint(100000, 999999)

	def create_email_content(self, recipient_email, subject, body):
		email_content = f"""\
From: {self.server_email}
To: {recipient_email}
Subject: {subject}

{body}
"""
		return email_content
	
	def send_email(self, recipient_email, subject, body):
		try:
			with smtplib.SMTP('smtp.gmail.com', 587) as server:
				server.starttls()  # Encrypt the connection
				server.login(self.server_email, self.password)  # Log in
				email_content = self.create_email_content(recipient_email, subject, body)
				server.sendmail(self.server_email, recipient_email, email_content)
			print(f"Email sent to {recipient_email}")
		except Exception as e:
			print(f"Failed to send email: {e}")
	
	def send_verification_code(self, recipient_email, verification_code):
		subject = "Your Verification Code"
		body = f"Your verification code is: {verification_code}"
		self.send_email(recipient_email, subject, body)
