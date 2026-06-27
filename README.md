# Sports Data Collection Using Public APIs

## Overview

This project demonstrates how to collect structured sports data from a public REST API using Python. The application retrieves information for 20 professional football clubs, processes the API response, and exports the data into CSV and JSON formats for further analysis.

The project showcases practical skills in API integration, JSON parsing, data processing, and dataset creation.

---

## Objectives

- Retrieve sports data from a public API.
- Parse JSON responses into structured records.
- Handle API requests and potential errors gracefully.
- Generate datasets suitable for analysis.
- Export data into CSV and JSON formats.

---

## Technologies Used

- Python 3.x
- Requests
- Pandas

---

## Public API

**TheSportsDB API**

https://www.thesportsdb.com/

TheSportsDB provides free access to sports-related information including teams, players, leagues, venues, and events.

---

## Features

- Retrieves data for 20 professional football clubs.
- Uses HTTP GET requests to communicate with a public REST API.
- Parses JSON responses into structured records.
- Implements basic exception handling for failed requests.
- Stores the collected data in both CSV and JSON formats.
- Automatically creates the output directory if it does not exist.
- Well-structured and modular Python code.

---

## Teams Included

- Arsenal
- Chelsea
- Liverpool
- Manchester United
- Manchester City
- Tottenham Hotspur
- FC Barcelona
- Real Madrid
- Atlético Madrid
- Bayern Munich
- Borussia Dortmund
- Juventus
- Inter Milan
- AC Milan
- Paris Saint-Germain
- Ajax
- Benfica
- Porto
- Celtic
- Galatasaray

---

## Project Structure

```
sports-data-collection/
│
├── app.py
├── requirements.txt
├── README.md
└── data/
    ├── sports_teams.csv
    └── sports_teams.json
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd sports-data-collection
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Project

Execute the following command:

```bash
python app.py
```

The application will:

1. Fetch data for all 20 football teams.
2. Process the API response.
3. Create a `data` folder (if it does not already exist).
4. Generate CSV and JSON datasets automatically.

---

## Output Files

After execution, the following files will be generated:

```
data/
├── sports_teams.csv
└── sports_teams.json
```

---

## Dataset Attributes

The generated dataset includes the following information:

| Field | Description |
|--------|-------------|
| Team | Team Name |
| League | Competition |
| Country | Country |
| Sport | Sport Type |
| Founded | Year Founded |
| Stadium | Home Stadium |
| Capacity | Stadium Capacity |
| Manager | Team Manager |
| Gender | Team Category |
| Website | Official Website |
| Facebook | Facebook Page |
| Twitter | Twitter/X Profile |
| Instagram | Instagram Profile |
| Description | Team Description |

---

## Error Handling

The application includes basic error handling to ensure reliable execution:

- Network timeout handling
- Invalid API response handling
- Missing team data handling
- HTTP request exception handling

---

## Learning Outcomes

This project demonstrates practical knowledge of:

- REST APIs
- HTTP Requests
- JSON Data Processing
- Data Collection
- Data Cleaning
- Dataset Creation
- CSV and JSON Export
- Python Automation
- Exception Handling
- Pandas DataFrames

---

## Future Improvements

Possible enhancements include:

- Collecting player statistics
- Match schedules and live scores
- League standings
- Data visualization dashboards
- Database integration (SQLite or PostgreSQL)
- Automated scheduled data collection
- Interactive web interface using Flask or Streamlit

