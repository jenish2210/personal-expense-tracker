import aiosmtplib
from email.message import EmailMessage
from app.config.settings import settings
from app.core.logging import logger

class EmailService:
    @staticmethod
    async def send_otp_email(to_email: str, otp_code: str, purpose: str) -> None:
        message = EmailMessage()
        message["From"] = settings.SMTP_EMAIL
        message["To"] = to_email
        message["Subject"] = f"Your Expense Tracker {purpose.title()} OTP: {otp_code}"
        
        body = f"""
Hello,

Your One-Time Password (OTP) for {purpose.upper()} in Personal Expense Tracker is:

  [{otp_code}]

This code is valid for 5 minutes. Do not share this code with anyone.

If you did not request this OTP, please ignore this email.

Best regards,
Personal Expense Tracker Team
        """
        message.set_content(body)
        
        try:
            if settings.SMTP_HOST and settings.SMTP_EMAIL != "noreply@expensetracker.com":
                await aiosmtplib.send(
                    message,
                    hostname=settings.SMTP_HOST,
                    port=settings.SMTP_PORT,
                    start_tls=True,
                    username=settings.SMTP_EMAIL,
                    password=settings.SMTP_PASSWORD
                )
                logger.info(f"OTP email successfully sent to {to_email}")
            else:
                logger.info(f"[DEV MOCK EMAIL] OTP for {to_email} ({purpose}): {otp_code}")
        except Exception as e:
            logger.error(f"Failed to send email to {to_email}: {e}. Logging OTP for DEV: {otp_code}")
