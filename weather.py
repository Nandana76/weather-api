import os

import requests

def load_env_file(filename=".env"):
    if not os.path.exists(filename):
        return

    with open(filename, "r") as env_file:
        for line in env_file:
            line = line.strip()

            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env_file()

city="shivamogga"

api_key=os.getenv("OPENWEATHER_API_KEY")

if not api_key:
    raise ValueError("OPENWEATHER_API_KEY environment variable is not set.")

url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response=requests.get(url)

data=response.json()

print("City:",data["name"])

print("Temperature:",data["main"]["temp"])

print("Weather:",data["weather"][0]["description"])

print(data)
