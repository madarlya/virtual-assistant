import requests

def weather():
    API_KEY = "42a62f547319ff34a44b7d088ef5de05"
    
    try:
        # Get city using IP
        city = requests.get("https://ipinfo.io/city").text.strip()
        
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        
        response = requests.get(url)
        data = response.json()
        
        if data["cod"] != 200:
            return "Sorry, I could not fetch the weather."
        
        temp = data["main"]["temp"]
        weather_desc = data["weather"][0]["description"]
        
        return f"The current weather in {city} is {weather_desc}. Temperature is {temp} degree Celsius."
    
    except Exception as e:
        return f"Sorry, I encountered an error while fetching weather: {str(e)}"