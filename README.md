# Rain Alert

A Python script that notifies you via WhatsApp if it's going to rain soon at your location.

## Description
This project uses the OpenWeatherMap API to check the weather forecast for your location. If rain is expected in the next few hours, it sends a WhatsApp message to specified phone numbers using the Twilio API.

## How It Works
- Fetches the weather forecast for your latitude and longitude.
- Checks if rain is expected in the next 4 forecast periods.
- If rain is detected, sends a WhatsApp message alert to each number in the list.

## Requirements
- Python 3.x
- requests
- twilio

## Setup
1. Install the required packages:
   ```bash
   pip install requests twilio
   ```
2. Get an API key from [OpenWeatherMap](https://openweathermap.org/api).
3. Set up a Twilio account and WhatsApp sandbox.
4. Update `API_KEY`, `account_sid`, `auth_token`, and phone numbers in `main.py`.

## Files
- `main.py`: Main script for checking the weather and sending alerts.

## Usage
```bash
python main.py
```
- The script will check the weather and send WhatsApp alerts if rain is expected.

## License
This project is for educational purposes. 