"""Email Sender — by Shabd Vyas. Uses SMTP (Gmail app password)."""
import os, smtplib, sys
from email.message import EmailMessage

def send(to, subject, body):
    sender = os.environ.get("EMAIL_ADDRESS")
    password = os.environ.get("EMAIL_PASSWORD")
    if not sender or not password:
        print("Set EMAIL_ADDRESS and EMAIL_PASSWORD environment variables first."); return
    msg = EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = sender, to, subject
    msg.set_content(body)
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender, password)
        smtp.send_message(msg)
    print("Email sent to", to)

if __name__ == "__main__":
    if len(sys.argv) >= 4:
        send(sys.argv[1], sys.argv[2], " ".join(sys.argv[3:]))
    else:
        print("Usage: python email_sender.py to@example.com Subject Message")
