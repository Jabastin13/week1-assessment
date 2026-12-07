import csv
import json
import os
import requests

# REST API - GET Request

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=5
    )

    response.raise_for_status()

    users = response.json()

    print("\nFirst 3 Users:")

    for user in users[:3]:
        print(
            user["id"],
            "-",
            user["name"],
            "-",
            user["email"]
        )

    # Nested JSON parsing

    first_user = users[0]

    name = first_user.get("name")
    city = first_user.get("address", {}).get("city")
    street = first_user.get("address", {}).get("street")

    print("\nNested JSON Details:")
    print("Name:", name)
    print("City:", city)
    print("Street:", street)

    # Save users.json

    with open("data/users.json", "w", encoding="utf-8") as file:
        json.dump(users, file, indent=4)

    print("users.json created successfully")

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)

from dotenv import load_dotenv
from pathlib import Path


# Find project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Load .env file
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("API_KEY")

print("API Key loaded:", API_KEY is not None)

employees = []

# Read CSV
with open("data/employees.csv", "r", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file)

    for row in reader:
        row = {key.strip(): value.strip() for key, value in row.items()}

        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])

        employees.append(row)

print("Rows read:", len(employees))


# Convert CSV data into JSON
with open("data/employees.json", "w") as file:
    json.dump(employees, file, indent=4)

print("employees.json created successfully")

# Filter high earners

high_earners = [
    emp for emp in employees
    if emp["salary"] > 50000
]


# Write high earners CSV

with open("data/high_earners.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=employees[0].keys()
    )

    writer.writeheader()
    writer.writerows(high_earners)


print("High earners:", len(high_earners))


try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")

    # Nested JSON parsing

first_user = users[0]

name = first_user.get("name")
city = first_user.get("address", {}).get("city")
street = first_user.get("address", {}).get("street")

print("\nNested JSON Details:")
print("Name:", name)
print("City:", city)
print("Street:", street)
