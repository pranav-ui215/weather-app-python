import requests

def get_weather(city):
    # a free service called wttr.in that doesn't require a password/API key
    url = f"https://wttr.in/{city}?format=j1"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        # Extracting the current weather details
        current = data['current_condition'][0]
        temp = current['temp_C']
        desc = current['weatherDesc'][0]['value']
        humidity = current['humidity']

        print(f"--- Weather in {city.capitalize()} ---")
        print(f"Temperature: {temp}°C")
        print(f"Condition: {desc}")
        print(f"Humidity: {humidity}%")
        
    except Exception as e:
        print("Error: Could not find city or network issue.")

city_input = input("Enter city name: ")
get_weather(city_input)