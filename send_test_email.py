"""Standalone script to send a test email using FarmVerse SMTP settings.
Usage:
  1. Set environment variables (or .env file) for:
     SMTP_HOST, SMTP_PORT, SMTP_USERNAME, SMTP_PASSWORD, SMTP_FROM_EMAIL, SUPPORT_INBOX
  2. python send_test_email.py --to you@example.com --subject "Test" --body "Hello"
"""
import os
import argparse
import smtplib
import ssl
from email.message import EmailMessage


def send_email(host, port, username, password, from_email, to_email, subject, body):
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = from_email
    msg['To'] = to_email
    msg.set_content(body)
    ctx = ssl.create_default_context()
    with smtplib.SMTP(host, port, timeout=30) as server:
        server.starttls(context=ctx)
        server.login(username, password)
        server.send_message(msg)
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--to', required=False, help='Recipient email (defaults to SUPPORT_INBOX)')
    parser.add_argument('--subject', default='FarmVerse Test Email')
    parser.add_argument('--body', default='This is a FarmVerse test email.')
    args = parser.parse_args()

    host = os.getenv('SMTP_HOST')
    port = int(os.getenv('SMTP_PORT', '587'))
    username = os.getenv('SMTP_USERNAME')
    password = os.getenv('SMTP_PASSWORD')
    from_email = os.getenv('SMTP_FROM_EMAIL', username)
    support_inbox = os.getenv('SUPPORT_INBOX', from_email)
    to_email = args.to or support_inbox

    if not all([host, username, password, from_email]):
        raise SystemExit('Missing SMTP environment variables.')

    send_email(host, port, username, password, from_email, to_email, args.subject, args.body)
    print(f'Sent test email to {to_email}')

if __name__ == '__main__':
    main()
