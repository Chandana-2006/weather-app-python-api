from utils import get_weather


def display_weather(data):
    city = data["name"]
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]

    print("\n------ Weather Report ------")
    print(f"City: {city}")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")
    print(f"Weather Condition: {condition}")
    print(f"Wind Speed: {wind_speed} m/s")
    print("----------------------------\n")


def main():
    print("===== Weather App =====")

    while True:
        city = input("Enter city name (or type exit): ").strip()

        if city.lower() == "exit":
            print("Exiting Weather App...")
            break

        if city == "":
            print("City name cannot be empty\n")
            continue

        weather_data = get_weather(city)

        if "error" in weather_data:
            print(f"Error: {weather_data['error']}\n")
        else:
            display_weather(weather_data)


if __name__ == "__main__":
    main()