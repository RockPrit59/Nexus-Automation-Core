import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from jinja2 import Environment, FileSystemLoader
import logging
import os
import config

class EmailSender:
    def __init__(self):
        # Set up the template engine to look in your templates folder
        template_dir = os.path.join(config.BASE_DIR, 'templates')
        self.env = Environment(loader=FileSystemLoader(template_dir))

    def send_report(self, subject, body_text, template_name="report.html"):
        try:
            # 1. Load the HTML template and inject the variables
            template = self.env.get_template(template_name)
            html_content = template.render(subject=subject, body=body_text)

            # 2. Build the Email Object
            msg = MIMEMultipart()
            msg['From'] = config.SENDER_EMAIL
            msg['To'] = config.RECEIVER_EMAIL
            msg['Subject'] = f"🤖 {subject}"
            msg.attach(MIMEText(html_content, 'html'))

            # 3. Safety Check: Dry Run if no real email is configured
            if config.SENDER_EMAIL == "your_email@gmail.com":
                logging.warning("Email Sender: Real credentials not found. Running in simulation mode.")
                print("\n" + "="*40)
                print(f"📨 SIMULATED EMAIL TO: {config.RECEIVER_EMAIL}")
                print(f"SUBJECT: {msg['Subject']}")
                print(f"BODY:\n{body_text}")
                print("="*40 + "\n")
                return True

            # 4. Send the real email via SMTP
            logging.info("Email Sender: Connecting to SMTP server...")
            server = smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT)
            server.starttls() # Secure the connection
            server.login(config.SENDER_EMAIL, config.APP_PASSWORD)
            server.send_message(msg)
            server.quit()
            
            logging.info(f"Email successfully sent to {config.RECEIVER_EMAIL}")
            return True
            
        except Exception as e:
            logging.error(f"Email Sender Error: {str(e)}")
            return False