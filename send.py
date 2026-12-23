"""Marhala 6: digest email karna, phir yaad rakhna."""
import json
import os
import smtplib
from datetime import date, datetime, timedelta, timezone
from email.message import EmailMessage

from checks import build_digest
from memory import MEMORY_FILE, load_memory, remember

PKT = timezone(timedelta(hours=5))


def secret(name):
    return os.environ[name].strip()


def send_email(subject, body):
    message = EmailMessage()
    message["From"] = secret("GMAIL_ADDRESS")
    message["To"] = secret("OWNER_EMAIL")
    message["Subject"] = subject
    message.set_content(body)
    password = secret("GMAIL_APP_PASSWORD").replace(" ", "")
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=60) as server:
        server.login(secret("GMAIL_ADDRESS"), password)
        server.send_message(message)


def main():
    today = datetime.now(PKT).strftime("%d %B %Y")
    try:
        digest, news = build_digest()
    except (Exception, SystemExit) as error:
        send_email(f"Subah News: aaj digest nahi bana ({today})", f"Wajah:\n{error}")
        raise
    send_email(f"Subah News - {today}", digest)
    memory = remember(news, load_memory(), date.today())
    MEMORY_FILE.write_text(json.dumps(memory, indent=2))
    print("Email bhej di gayi")


if __name__ == "__main__":
    main()
