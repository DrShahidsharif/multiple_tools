import requests
from agents import Agent, Runner, function_tool, set_tracing_disabled
set_tracing_disabled(True)
from my_confg.gemini_confg import MODEL, weather_api_key

@function_tool
def add(a: int, b: int) -> int:
    """Adds two numbers."""
    return a + b

@function_tool
def get_weather(location: str) -> str:
    """
    Gets current weather and 3-day forecast using WeatherAPI.
    """
    base_url = base_url,
    params = {
        "key": weather_api_key,
        "q": location,
        "days": 3,
        "aqi": "no",
        "alerts": "no"
    }

    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        data = response.json()

        location_info = data["location"]
        current = data["current"]
        forecast_days = data["forecast"]["forecastday"]

        city = location_info["name"]
        country = location_info["country"]
        temp_c = current["temp_c"]
        condition = current["condition"]["text"]

        forecast_summary = "\n".join(
            [
                f"- {day['date']}: {day['day']['condition']['text']}, "
                f"High: {day['day']['maxtemp_c']}°C, Low: {day['day']['mintemp_c']}°C"
                for day in forecast_days
            ]
        )

        return (
            f"Weather for {city}, {country}:\n"
            f"Current: {temp_c}°C, {condition}\n"
            f"Forecast:\n{forecast_summary}"
        )

    except requests.exceptions.RequestException as e:
        return f"Failed to fetch weather data: {e}"
    except KeyError:
        return f"Invalid response from weather service for location: {location}"


def main():
    print("\nWelcome to the Multi-Tool Bot!")
    print("You can:\n   - Ask me to add two numbers\n   - Ask me the weather of any city")
    print("Type 'exit' or 'quit' to end.\n")

    agent = Agent(
        name="Multi-Tool Bot",
        instructions="A helpful Multi-Tool Agent. Use the add tool to add two numbers and the weather tool to get weather information.",
        model=MODEL,
        tools=[add, get_weather],
    )

    while True:
        user_question = input(" You :> = ").strip()

        if not user_question:
            print("Goodbye!")
            break
        if user_question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        result = Runner.run_sync(agent, user_question)
        print("Bot:", result.final_output)

if __name__ == "__main__":
    main()