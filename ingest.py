import sys, time
import json
import os
import requests
from dotenv import load_dotenv

load_dotenv()                          # reads .env
API_KEY = os.environ["NPS_API_KEY"]
URL = "https://developer.nps.gov/api/v1/thingstodo"

def fetch_page(start, limit=50):
    try:
        response = requests.get(
            URL,
            headers={"X-Api-Key": API_KEY},
            params={"start": start, "limit": limit},       
            timeout=30,
        )
    except requests.exceptions.RequestException as error:
        print("Could not reach NPS:", error)
        sys.exit(1)                #1 = error found

    if response.status_code != 200:
        print(response.status_code, response.text)          
        sys.exit(1)
    return response.json()

#fetching all data from the API, total 3549 records and 50 per page
page = fetch_page(0)
print(page["total"], len(page["data"]))

all_things = []    #storing all fetched data in this list

page = fetch_page(0)  #stating with 0
all_things.extend(page["data"])
total = int(page["total"])

start = 50          #page 0 is already done

while start < total:
    page = fetch_page(start)
    all_things.extend(page["data"])
    start += 50
    time.sleep(1)   #to avoid hitting the API too quickly

print(len(all_things), total)

#save fetched data to a json file 
with open("data/raw_things.json", "w") as file:
    json.dump(all_things, file, indent=2)
print(f"Saved {len(all_things)} records")

