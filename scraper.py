import requests
from bs4 import BeautifulSoup

def get_weather(city):
    city = city.replace(" ", "-")
    url = f"https://www.timeanddate.com/weather/india/{city.lower()}"
    res = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    
    if res.status_code != 200:
        return {"error": "Could not fetch data"}

    soup = BeautifulSoup(res.text, "html.parser")

    try:
        temperature = soup.find("div", class_="h2").text.strip()
        condition = soup.find("p").text.strip()
        return {
            "city": city.title(),
            "temperature": temperature,
            "condition": condition
        }
    except:
        return {"error": "City not found or format changed"}
