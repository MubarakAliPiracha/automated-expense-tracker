import requests

def get_weather(city, api_key):
    # The URL we are sending our request to
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    # The parameters
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric'
    }

    try:
        # Send the GET request
        response = requests.get(base_url, params=params)
        data = response.json()

        if response.status_code == 200:
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            humidity = data['main']['humidity']
            
            print(f"\n--- Weather in {city.capitalize()} ---")
            print(f"Temperature: {temp}°C")
            print(f"Condition: {desc}")
            print(f"Humidity: {humidity}%")
        else:
            print("City not found. Please check the spelling.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Your API key
    api_key = "6f2397dadbe5096dc64660e8eee34df1" 
    
    while True:
        city = input("\nEnter city name (or 'q' to quit): ")
        if city.lower() == 'q':
            break
        get_weather(city, api_key)