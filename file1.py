from datetime import datetime, timezone, timedelta
from urllib.request import urlopen
from urllib.parse import quote
import json
import time
import enum
def change_time():
    country = input("enter country : ").strip().lower()
    city = input("enter city name : ").strip()
    search_url = (
        "https://geocoding-api.open-meteo.com/v1/search?name="
        + quote(city)
        + "&count=10&format=json"
    )
    with urlopen(search_url, timeout=10) as response:
        places = json.load(response).get("results", [])
    place = None
    for item in places:
        if country == item["country"].lower() or country == item["country_code"].lower():
            place = item
            break
    if place is None:
        print("No matching city found.")
        return None
    forecast_url = (
        "https://api.open-meteo.com/v1/forecast?latitude="
        + str(place["latitude"])
        + "&longitude="
        + str(place["longitude"])
        + "&current=temperature_2m&timezone=auto"
    )
    with urlopen(forecast_url, timeout=10) as response:
        info = json.load(response)
    return timezone(timedelta(seconds=info["utc_offset_seconds"]))


def clock():
    tz = change_time()
    if tz is None:
        return
    while True:
        shown = datetime.now(tz).strftime("%H:%M:%S")
        print("--------------------------------")
        print("Clock\n")
        print(shown, end="\r", flush=True)
        time.sleep(1)
        

def menu():
    enum = {
        "1": "Clock",
        "2": "Change time zone",
        "3": "Quit"
    }
    for key, value in enum.items():
        print(f"{key}. {value}\n")
    choice = input("Enter your choice: ")
    if choice == "1":
        clock()
    elif choice == "2":
        change_time()
    elif choice == "3":
        print("Thank you , Goodbye!")
    else:
        print("Invalid choice")
        menu()

if __name__ == "__main__":
    menu()