import smtplib
import random

from services.env_manager import EnvManager

class SendEmail:
	def __init__(self):
		self.env_manager = EnvManager('server.env')
		self.server_email = self.env_manager.getEnv('SERVER_EMAIL')
		self.password = self.env_manager.getEnv('PASSWORD')
	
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
	
	def send_email(self, subject, body):
		if self.env_manager.getEnv('VERIFIED') == "True":
			try:
				with smtplib.SMTP('smtp.gmail.com', 587) as server:
					recipient_email = self.env_manager.getEnv('EMAIL')
					server.starttls()  # Encrypt the connection
					server.login(self.server_email, self.password)  # Log in
					email_content = self.create_email_content(recipient_email, subject, body)
					server.sendmail(self.server_email, recipient_email, email_content)
				print(f"Email sent to {recipient_email}")
			except Exception as e:
				raise ValueError(f"Failed to send email: {e}")
		else:
			print("Email is not verified...")
	
	async def send_verification_code(self, recipient_email, verification_code):
		subject = "Your Verification Code"
		body = f"Your verification code is: {verification_code}"
		await self.send_email(subject, body)
		
	async def send_alert(self, recipient_email):
		subject = "ALERT, ALERT!"
		body = "We have detected motion from your IDD! Please check IDD to disable alert, or contact authorities immediately!"
		await self.send_email(subject, body)
		

