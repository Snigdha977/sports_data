import os
import requests
import pandas as pd
from time import sleep

# -----------------------------
# Configuration
# -----------------------------

BASE_URL = "https://www.thesportsdb.com/api/v1/json/3/searchteams.php"

TEAMS = [
    "Arsenal",
    "Chelsea",
    "Liverpool",
    "Manchester United",
    "Manchester City",
    "Tottenham",
    "Barcelona",
    "Real Madrid",
    "Atletico Madrid",
    "Bayern Munich",
    "Borussia Dortmund",
    "Juventus",
    "Inter Milan",
    "AC Milan",
    "Paris Saint-Germain",
    "Ajax",
    "Benfica",
    "Porto",
    "Celtic",
    "Galatasaray"
]


# -----------------------------
# Fetch Team Data
# -----------------------------

def fetch_team(team_name):
    try:
        response = requests.get(
            BASE_URL,
            params={"t": team_name},
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        if not data["teams"]:
            print(f"❌ No data found for {team_name}")
            return None

        team = data["teams"][0]

        return {
            "Team": team.get("strTeam"),
            "League": team.get("strLeague"),
            "Country": team.get("strCountry"),
            "Sport": team.get("strSport"),
            "Founded": team.get("intFormedYear"),
            "Stadium": team.get("strStadium"),
            "Capacity": team.get("intStadiumCapacity"),
            "Manager": team.get("strManager"),
            "Gender": team.get("strGender"),
            "Website": team.get("strWebsite"),
            "Facebook": team.get("strFacebook"),
            "Twitter": team.get("strTwitter"),
            "Instagram": team.get("strInstagram"),
            "Description": team.get("strDescriptionEN")
        }

    except requests.exceptions.RequestException as e:
        print(f"Error fetching {team_name}: {e}")
        return None


# -----------------------------
# Main Program
# -----------------------------

def main():

    records = []

    print("Collecting sports data...\n")

    for team in TEAMS:

        print(f"Fetching {team}...")

        info = fetch_team(team)

        if info:
            records.append(info)

        sleep(1)

    if not records:
        print("No data collected.")
        return

    os.makedirs("data", exist_ok=True)

    df = pd.DataFrame(records)

    csv_path = "data/sports_teams.csv"
    json_path = "data/sports_teams.json"

    df.to_csv(csv_path, index=False)
    df.to_json(json_path, orient="records", indent=4)

    print("\n===============================")
    print("Collection Complete")
    print("===============================")
    print(f"Teams Collected : {len(df)}")
    print(f"CSV Saved       : {csv_path}")
    print(f"JSON Saved      : {json_path}")

    print("\nPreview:")
    print(df.head())


if __name__ == "__main__":
    main()