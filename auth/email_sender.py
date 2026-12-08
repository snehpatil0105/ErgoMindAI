import os
from pathlib import Path
from dotenv import load_dotenv
import smtplib

from email.mime.text import MIMEText

load_dotenv(
    Path(__file__).resolve().parent.parent / ".env"
)

class EmailSender:

    def __init__(self):

        self.sender_email = os.getenv("MAIL_USERNAME")

        self.app_password = os.getenv("MAIL_PASSWORD")

    # ==========================
    # SEND OTP
    # ==========================

    def send_otp(
        self,
        receiver_email,
        otp
    ):
        if not self.sender_email or not self.app_password:
            print("Email credentials are not configured.")
            return False

        subject = "ErgoMind AI OTP"

        body = (
            f"Your OTP is: {otp}"
        )

        message = MIMEText(body)

        message["Subject"] = subject

        message["From"] = (
            self.sender_email
        )

        message["To"] = receiver_email

        try:

            server = smtplib.SMTP(

                "smtp.gmail.com",

                587
            )

            server.starttls()

            server.login(

                self.sender_email,

                self.app_password
            )

            server.sendmail(

                self.sender_email,

                receiver_email,

                message.as_string()
            )

            server.quit()

            return True

        except Exception as error:

            print(
                f"Email Error: {error}"
            )

            return False