# Email Reminder: Python
### A simple app that can automatically send emails at a scheduled time.

## 🌱 Why this project?  
This repository demonstrates how I **incrementally design, scale, and improve** systems while learning python:  
- ⚡ Baseline MVP(minimum Viable Project)  
- 🎯 Adding meaningful features  
- 🧩 Decoupling for scalability  
- ☁️ Making it cloud-ready 

## 🛠️ Start Project locally
 If you are going to run the project using terminal, run the command,``python main.py``
 or else if you are using PyCharm, just hit the run button!.

## ☁️ Deply the app to a server
To deply the app in a server & to run the function daily, can use [PythonAnywhere](https://www.pythonanywhere.com/) 
which is free for small projects. Once logged in to the account, in the **Files** section 
upload the ``main.py, reminders.csv, .env``. In the **Task** section set the timer to run 
the app daily.

### 🛠️ upload APIs to the server:
- The ``flask_app.py`` file resides in the root directory which has the all the required apis. And 
to access the apis, we need the apis to be available in a running server. 
- Thus, go to **Web** section in PythonAnywhere -> **Add a new web app** -> click **Next** -> Select a python version (Last one)->
click ***Next***.
- After creating a new web app go to **Files**, click on  **my_site** link, where you can find in your left hand side.
- Then open the ```flask_app.py``` replace the content with the content of the file we have. Save it.
- Reload the web app to apply the changes then in the url hit ``<username>.pythonanywhere.com/add``.
- If you are getting "Method not allowed" message, then you are in right path.(It's because add is not a GET method but POST in ``flask_app.py`` )

### 🛠️ Test the api with test data:
```aiignore
import requests

data = {
    "date": "25-10-09",
    "time": "8.00",
    "email": "jananie.kum@gmail.com",
    "message": "Go to Gym",
    "repeat_interval": "3d"
}
response = requests.post("https://jananie.pythonanywhere.com/add",
                         json=data)
```
run ``pythin scratch.py`` to add record to reminder csv file.  You can verify by ***Files***-> open ``reminder.csv``