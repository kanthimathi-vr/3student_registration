# utils.py
from flask_mail import Mail, Message
from twilio.rest import Client

mail = None  # will initialize later

def init_mail(app):
    """Initialize Flask-Mail with app config"""
    global mail
    app.config['MAIL_SERVER'] = 'smtp.gmail.com'
    app.config['MAIL_PORT'] = 587
    app.config['MAIL_USE_TLS'] = True
    app.config['MAIL_USERNAME'] = 'your_email@gmail.com'
    app.config['MAIL_PASSWORD'] = 'your_email_password'
    mail = Mail(app)

def send_email(to, subject, body):
    try:
        if not mail:
            print("Mail not initialized")
            return
        msg = Message(subject, sender=mail.app.config['MAIL_USERNAME'], recipients=[to])
        msg.body = body
        mail.send(msg)
    except Exception as e:
        print("Email failed:", e)

# Twilio SMS
TWILIO_SID = 'your_twilio_sid'
TWILIO_AUTH = 'your_twilio_auth'
TWILIO_PHONE = '+1234567890'

def send_sms(to, body):
    try:
        client = Client(TWILIO_SID, TWILIO_AUTH)
        client.messages.create(body=body, from_=TWILIO_PHONE, to=to)
    except Exception as e:
        print("SMS failed:", e)
