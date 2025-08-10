import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

EMAIL_ON  = os.getenv("EMAIL_ON", "false").lower() == "true"
SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")
EMAIL_TO  = os.getenv("EMAIL_TO")

def send_notification(name: str, email: str, message: str):
    if not EMAIL_ON or not (SMTP_USER and SMTP_PASS and EMAIL_TO):
        return
    msg = EmailMessage()
    msg["Subject"] = f"[Contact] {name} submitted the form"
    msg["From"] = SMTP_USER
    msg["To"] = EMAIL_TO
    msg.set_content(f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}")

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as s:
        s.starttls()
        s.login(SMTP_USER, SMTP_PASS)
        s.send_message(msg)
