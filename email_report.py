"""
Email Report Module
Sends the DA & Backlinks Excel report to manager via Gmail SMTP.
"""

import os
import sys
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from datetime import datetime

# Load environment variables from .env
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

# ---------------------------------------------------------------------------
# Configuration (loaded from .env)
# ---------------------------------------------------------------------------
GMAIL_USER = os.getenv("GMAIL_USER", "nevasai2025@gmail.com")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD", "")
MANAGER_EMAIL = os.getenv("MANAGER_EMAIL", "prabhupop55@gmail.com")

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587


def send_report(report_path, recipient=None):
    """
    Send the Excel report as an email attachment.

    Args:
        report_path: Absolute path to the Excel file
        recipient: Override recipient email (defaults to MANAGER_EMAIL)

    Returns:
        True if sent successfully, False otherwise
    """
    if not GMAIL_APP_PASSWORD:
        print("[!] ERROR: GMAIL_APP_PASSWORD not set in .env file.")
        print("    Please generate a Gmail App Password and add it to .env")
        print("    See: https://myaccount.google.com/apppasswords")
        return False

    if not os.path.exists(report_path):
        print(f"[!] ERROR: Report file not found: {report_path}")
        return False

    to_email = recipient or MANAGER_EMAIL
    today = datetime.now().strftime("%Y-%m-%d")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Build email
    msg = MIMEMultipart()
    msg["From"] = GMAIL_USER
    msg["To"] = to_email
    msg["Subject"] = f"DA & Backlinks Report - {today}"

    body = f"""Hi,

Please find attached the Domain Authority & Backlinks Report for Nevas Technologies.

Report Details:
  - Generated on: {timestamp}
  - Source: SmallSEOTools (DA/PA) + Ahrefs (DR/Backlinks)
  - Website: https://www.nevastech.com

This is an automated report generated daily at 8:00 AM.

Best regards,
DA/PA Checker Bot
"""
    msg.attach(MIMEText(body, "plain"))

    # Attach Excel file
    filename = os.path.basename(report_path)
    try:
        with open(report_path, "rb") as f:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(f.read())
        encoders.encode_base64(part)
        part.add_header("Content-Disposition", f"attachment; filename={filename}")
        msg.attach(part)
    except Exception as ex:
        print(f"[!] ERROR: Could not read report file: {ex}")
        return False

    # Send email
    try:
        print(f"[*] Connecting to {SMTP_SERVER}:{SMTP_PORT} ...")
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.ehlo()
        server.starttls()
        server.ehlo()

        print(f"[*] Logging in as {GMAIL_USER} ...")
        server.login(GMAIL_USER, GMAIL_APP_PASSWORD)

        print(f"[*] Sending report to {to_email} ...")
        server.sendmail(GMAIL_USER, to_email, msg.as_string())
        server.quit()

        print(f"[OK] Email sent successfully to {to_email}")
        print(f"     Subject: DA & Backlinks Report - {today}")
        print(f"     Attachment: {filename}")
        return True

    except smtplib.SMTPAuthenticationError:
        print("[!] ERROR: Gmail authentication failed.")
        print("    Check your GMAIL_APP_PASSWORD in .env")
        print("    Make sure 2-Step Verification is enabled and you're using an App Password")
        return False
    except Exception as ex:
        print(f"[!] ERROR: Failed to send email: {ex}")
        return False


def send_test_email():
    """Send a test email to verify SMTP credentials work."""
    if not GMAIL_APP_PASSWORD:
        print("[!] ERROR: GMAIL_APP_PASSWORD not set in .env file.")
        print("    Please generate a Gmail App Password and add it to .env")
        return False

    today = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    msg = MIMEMultipart()
    msg["From"] = GMAIL_USER
    msg["To"] = MANAGER_EMAIL
    msg["Subject"] = f"[TEST] DA & Backlinks Report Email - {today}"

    body = f"""Hi,

This is a TEST email from the DA & Backlinks Report automation.

If you received this email, the email configuration is working correctly!

  Sender: {GMAIL_USER}
  Recipient: {MANAGER_EMAIL}
  Timestamp: {today}

No further action needed.

Best regards,
DA/PA Checker Bot
"""
    msg.attach(MIMEText(body, "plain"))

    try:
        print(f"[*] Sending test email ...")
        print(f"    From: {GMAIL_USER}")
        print(f"    To:   {MANAGER_EMAIL}")

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.ehlo()
        server.starttls()
        server.ehlo()
        server.login(GMAIL_USER, GMAIL_APP_PASSWORD)
        server.sendmail(GMAIL_USER, MANAGER_EMAIL, msg.as_string())
        server.quit()

        print(f"[OK] Test email sent successfully!")
        return True

    except smtplib.SMTPAuthenticationError:
        print("[!] ERROR: Gmail authentication failed.")
        print("    Check your GMAIL_APP_PASSWORD in .env")
        return False
    except Exception as ex:
        print(f"[!] ERROR: {ex}")
        return False


if __name__ == "__main__":
    if "--test" in sys.argv:
        print("=" * 50)
        print("  Email Configuration Test")
        print("=" * 50)
        send_test_email()
    else:
        print("Usage:")
        print("  python email_report.py --test    Send a test email")
        print()
        print("This module is normally called by run_and_email.py")
