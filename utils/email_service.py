"""
Email Alert Service
Handles sending SMTP emails for academic risk notifications.
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask import current_app

def send_email(subject, recipient_email, body):
    """Base function to send a plain-text email using SMTP configurations from config.py."""
    msg = MIMEMultipart()
    msg['From'] = current_app.config['MAIL_DEFAULT_SENDER']
    msg['To'] = recipient_email
    msg['Subject'] = subject

    msg.attach(MIMEText(body, 'plain'))

    try:
        # SMTP Server initialization
        server = smtplib.SMTP(current_app.config['MAIL_SERVER'], current_app.config['MAIL_PORT'])
        server.starttls() # Secure the connection
        server.login(current_app.config['MAIL_USERNAME'], current_app.config['MAIL_PASSWORD'])
        server.sendmail(current_app.config['MAIL_DEFAULT_SENDER'], recipient_email, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        # Logs connection errors for developer awareness
        print(f"SMTP Error: {e}")
        return False

def send_risk_alert(recipient_email, student_name, course_name, alert_type, value):
    """Specific function to trigger Academic Warnings for Attendance or Marks."""
    subject = f"Smart Campus Alert: academic Warning for {course_name}"
    body = f"Hello {student_name},\n\n This is an automated notification from the Academic Department regarding your status in {course_name}.\n\n"
    
    if alert_type == "attendance":
        body += f"Warning: Your current attendance is {value}%, which is below the required 75% threshold.\n\n"
    elif alert_type == "marks":
        body += f"Warning: Your performance in the current assessment resulted in a total of {value}, which is below the passing limit (40).\n\n"
    
    body += "Please schedule a meeting with your faculty advisor to discuss your academic progress.\n\n"
    body += "Regards,\nAcademic Administration\nSmart Campus Management System"
    
    # Delegate to base email sender
    return send_email(subject, recipient_email, body)
