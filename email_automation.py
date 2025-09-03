import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# ---------- CONFIGURATION ----------
SENDER_EMAIL = "pogulasaiankitha@gmail.com"
SENDER_PASSWORD = "hhny yrkg vzsw kxzh"   # App password from Google (not normal password)
RECEIVER_EMAIL = "saiankithapogula@gmail.com"
SUBJECT = "Daily Reminder"
BODY = """
Hello 👋,

This is an automated reminder sent using Python!

Stay consistent and keep learning every day 🚀

Regards,  
Your Automation Script
"""

# ---------- CREATE EMAIL ----------
message = MIMEMultipart()
message["From"] = SENDER_EMAIL
message["To"] = RECEIVER_EMAIL
message["Subject"] = SUBJECT
message.attach(MIMEText(BODY, "plain"))

# ---------- SEND EMAIL ----------
try:
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()  # secure connection
    server.login(SENDER_EMAIL, SENDER_PASSWORD)
    server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, message.as_string())
    server.quit()
    print("✅ Email sent successfully!")
except Exception as e:
    print("❌ Error:", e)
