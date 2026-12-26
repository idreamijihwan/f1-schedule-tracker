from datetime import date
import json
import urllib.request


def fetch_races(year):
    url = f"https://api.jolpi.ca/ergast/f1/{year}.json"
    with urllib.request.urlopen(url, timeout=10) as response:
        data = json.load(response)
    return data["MRData"]["RaceTable"]["Races"]


def fetch_driver_standings(year):
    url = f"https://api.jolpi.ca/ergast/f1/{year}/driverstandings.json"
    with urllib.request.urlopen(url, timeout=10) as response:
        data = json.load(response)
    standings_lists = data["MRData"]["StandingsTable"]["StandingsLists"]
    if not standings_lists:
        return []
    return standings_lists[0]["DriverStandings"]


def main():
    today = date.today()
    races = fetch_races(today.year)

    upcoming = [
        race for race in races
        if date.fromisoformat(race["date"]) >= today
    ]

    if not upcoming:
        races = fetch_races(today.year + 1)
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
        print("No upcoming races found.")
        print(f"\n{today.year} driver standings (top 5):")
        
        standings = fetch_driver_standings(today.year)
        for standing in standings[:5]:
            driver = standing["Driver"]
            name = f"{driver['givenName']} {driver['familyName']}"
            print(
                f"{standing['position']}. {name} - "
                f"{standing['points']} points, {standing['wins']} wins"
        )
        
if __name__ == "__main__":
    main()