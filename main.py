from datetime import date
import json
import urllib.request

API_URL = "https://api.jolpi.ca/ergast/f1/current.json"


def fetch_races():
    with urllib.request.urlopen(API_URL, timeout=10) as response:
        data = json.load(response)
    return data["MRData"]["RaceTable"]["Races"]


def main():
    races = fetch_races()
    today = date.today()

    upcoming = [
        race for race in races
        if date.fromisoformat(race["date"]) >= today
    ]

    if upcoming:
        next_race = upcoming[0]
        race_date = date.fromisoformat(next_race["date"])
        days_left = (race_date - today).days
        location = next_race["Circuit"]["Location"]

        print(f"Next race: {next_race['raceName']}")
        print(f"Date: {next_race['date']}")
        print(f"Location: {location['locality']}, {location['country']}")
        print(f"Days until race: {days_left}")
    else:
        print("No upcoming races this season.")
        
if __name__ == "__main__":
    main()