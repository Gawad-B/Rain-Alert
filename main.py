import requests
from twilio.rest import Client
API_KEY = ""
API_URL = ""

numbers = ['', '', '']

parameters = {
    "lat":"",
    "lon":"",
    "appid":API_KEY,
    "cnt":"",
}

response = requests.get(API_URL, params = parameters)
response.raise_for_status()
weather_data = response.json()
weather = [item["weather"][0]["id"] for item in weather_data["list"] if item["weather"][0]["id"] < 700]
if weather:
    account_sid = ''
    auth_token = ''
    client = Client(account_sid, auth_token)
    for number in numbers:
        message = client.messages.create(
        from_='',
        body="It's going to rain today. Remember to bring an ☔",
        to=f'whatsapp:{number}'
        )

    print(message.sid)
