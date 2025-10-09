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
