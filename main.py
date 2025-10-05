import csv
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv
import os
from datetime import datetime

load_dotenv()
email_address=os.getenv('EMAIL_ADDRESS')
email_password=os.getenv('EMAIL_PASSWORD')

with open("reminders.csv") as file:
    reader=csv.DictReader(file)
    reminders=list(reader)

remainings=[]

for r in reminders:
    if(r['date']== datetime.now().strftime("%Y-%m-%d")):
        msg= EmailMessage()
        msg['Subject']="⏰ Your Reminder for Today"
        msg['From']='Awsome Reminder'
        msg['To']= r['email']
        msg.set_content(f"Message: {r['message']}\n"
                        f"Date: {r['date']}\n"
                        f"Time: {r['time']}\n")
        with smtplib.SMTP("smtp.gmail.com",587) as smtp:
            smtp.starttls()
            smtp.login(email_address,email_password)
            smtp.send_message(msg)
    else:
        remainings.append(r)

with open("reminders.csv","w") as file:
    writer= csv.DictWriter(file, fieldnames=["date", "time","email","message"])
    writer.writeheader()
    writer.writerows(remainings)
    '''TODO: Future Improvements
    1). A way to update the row with sent column(True or False) without deleting the row
    2). If rows are deleting, remove empty rows
    3). Consider time zones, use UTC time to store date in DB & 
    conditional checks.
    4). Add cron job to check the reminders in every day morning
    '''

