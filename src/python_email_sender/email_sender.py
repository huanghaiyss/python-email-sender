
import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

GOOGLE_APP_PASSWORD = os.getenv("GOOGLE_APP_PASSWORD")

def send_email(from_email: str, to_email: str, subject: str, body: str):
    msg = EmailMessage()
    msg["From"] = from_email
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as s:
        s.login(from_email, GOOGLE_APP_PASSWORD)
        s.send_message(msg)