import json
import urllib.request

API_URL = "https://api.jolpi.ca/ergast/f1/current.json"


def fetch_races():
    with urllib.request.urlopen(API_URL, timeout=10) as response:
        data = json.load(response)
    return data["MRData"]["RaceTable"]["Races"]


def main():
    races = fetch_races()
    print(f"Total races: {len(races)}\n")

    for race in races:
        circuit = race["Circuit"]
        location = circuit["Location"]
        print(
            f"Round {race['round']}: {race['raceName']} | "
            f"{race['date']} | {location['locality']}, {location['country']}"
        )


if __name__ == "__main__":
    main()