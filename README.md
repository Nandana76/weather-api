# Weather API

A simple Python program that fetches current weather data from the OpenWeatherMap API and prints the city name, temperature, weather description, and full API response.

## Requirements

- Python 3
- `requests` package
- OpenWeatherMap API key

## Setup

Install the required package:

```bash
pip install requests
```

Set your OpenWeatherMap API key as an environment variable.

For the current PowerShell window only:

```powershell
$env:OPENWEATHER_API_KEY = "your_api_key_here"
```

To save it permanently on Windows:

```powershell
setx OPENWEATHER_API_KEY "your_api_key_here"
```

After using `setx`, close and reopen your terminal before running the program.

## Run

From this project folder, run:

```bash
python weather.py
```

If `python` does not work on your system, try:

```bash
py weather.py
```

## Change the City

Open `weather.py` and update this line:

```python
city = "shivamogga"
```

For example:

```python
city = "Bengaluru"
```

## API Key Note

The script reads the API key from the `OPENWEATHER_API_KEY` environment variable. Avoid committing real API keys in code.
