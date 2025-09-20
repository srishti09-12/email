import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Email account credentials
sender_email = "your_outlook_email@outlook.com"
password = "your_password"   # Use your Outlook password or App Password
receiver_email = "receiver@example.com"

# Create the email
msg = MIMEMultipart()
msg["From"] = sender_email
msg["To"] = receiver_email
msg["Subject"] = "Test Email from Python (Outlook)"

# Email body
body = "Hello, this is a test email sent from Python using Outlook SMTP!"
msg.attach(MIMEText(body, "plain"))

try:
    # Connect to Outlook SMTP server
    server = smtplib.SMTP("smtp.office365.com", 587)
    server.starttls()  # Secure connection
    server.login(sender_email, password)  # Login
    server.sendmail(sender_email, receiver_email, msg.as_string())  # Send email
    print("Email sent successfully!")
except Exception as e:
    print("Error:", e)
finally:
    server.quit()



import tkinter as tk
from tkinter import scrolledtext

def show_popup(title, message):
    root = tk.Tk()
    root.title(title)
    root.geometry("400x200")
    txt = scrolledtext.ScrolledText(root, wrap=tk.WORD)
    txt.insert(tk.END, message)
    txt.pack(expand=True, fill='both')
    root.mainloop()

long_message = "Very long alert message that exceeds notification limits..."
show_popup("Alert", long_message)
