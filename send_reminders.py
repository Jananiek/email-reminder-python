import csv
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv
import os
from datetime import datetime
import dateutil.relativedelta as relativedelta

intervals={'y':'years','m':'months','d':'days'}


def load_credentials():
    load_dotenv()
    email_address=os.getenv('EMAIL_ADDRESS')
    email_password=os.getenv('EMAIL_PASSWORD')
    return email_address, email_password

def load_reminders(filePath="reminders.csv"):
    with open("reminders.csv") as file:
        reader=csv.DictReader(file)
        reminders=list(reader)
        return reminders


def login_to_email(email,password):
    smtp= smtplib.SMTP("smtp.gmail.com", 587)
    smtp.starttls()
    smtp.login(email,password)
    return smtp

def create_email(r):
    msg = EmailMessage()
    msg['Subject'] = "⏰ Your Reminder for Today"
    msg['From'] = 'Awsome Reminder'
    msg['To'] = r['email']
    msg.set_content(f"Message: {r['message']}\n"
                    f"Date: {r['date']}\n"
                    f"Time: {r['time']}\n")
    return msg

def save_reminders(remaining):
    with open("reminders.csv","w") as file:
        writer= csv.DictWriter(file, fieldnames=["date", "time",
                                                 "email","message","repeat_interval"])

        writer.writeheader()
        writer.writerows(remaining)
        '''TODO: Future Improvements
        1). A way to update the row with sent column(True or False) without deleting the row
        2). If rows are deleting, remove empty rows
        3). Consider time zones, use UTC time to store date in DB & 
        conditional checks.
        4). Add cron job to check the reminders in every day morning
        '''

def calculate_next_date(date_str, repeat_interval):
    date=datetime.strptime(date_str,"%Y-%m-%d")
    unit=repeat_interval[-1]
    value=int(repeat_interval[:-1])
    interval=intervals[unit]

    # pass parameters dynamically by unpacking a dictionary
    nextdate=date+relativedelta.relativedelta(**{interval:value})

    return nextdate.strftime("%Y-%m-%d")

remaining=[]
today=datetime.now().strftime("%Y-%m-%d")
email_address, email_password=load_credentials()
reminders=load_reminders()
smtp=login_to_email(email_address, email_password)


for r in reminders:
    if r['date'] == today:
        msg = create_email(r)
        smtp.send_message(msg)
        if r.get('repeat_interval'):
            nextdate=calculate_next_date(r['date'], r['repeat_interval'])
            r['date']= nextdate
            remaining.append(r)
    else:
        remaining.append(r)

save_reminders(remaining)




