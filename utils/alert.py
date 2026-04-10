import smtplib

def send_alert(msg):
    sender = "your_email@gmail.com"
    password = "your_password"

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender, password)
    server.sendmail(sender, sender, msg)
    server.quit()