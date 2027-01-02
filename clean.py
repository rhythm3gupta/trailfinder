import json
#helper functions for cleaning data 
from bs4 import BeautifulSoup

def to_bool(text):   #converts text to boolean
    if text== "true":
        return True 
    if text == "false":
        return False
    return None

def to_float(text):   #converts text to float value
    try:
        return float(text)
    except ValueError:
        return None

def strip_html(text): 
    data = BeautifulSoup(text, "html.parser").get_text(" ")   #removes html tags and returns text
    info = " ".join(data.split()) #removes extra spaces 
    return info

def clean_hike(raw): #cleans the raw data and returns a dict with required fields
    #hike or not hike?
    is_hike = False 
    for activity in raw["activities"]:
        if "hik" in activity["name"].lower():
            is_hike = True  #it is a hike if "hik" is there
    if not is_hike:
        return None

    #does it have coordinates?
    lat = to_float(raw["latitude"])
    lon = to_float(raw["longitude"])
    if lat is None or lon is None:
        return None

    #does it belong to a park?
    if len(raw["relatedParks"]) == 0:
        return None

    park = raw["relatedParks"][0]   #the first park in the list

    return {
        "id": raw["id"],
        "url": raw["url"],
        "name": raw["title"],
        "park_code": park["parkCode"],
        "park_name": park["fullName"],
        "states": park["states"],
        "description": strip_html(raw["longDescription"]),
        "short_description": strip_html(raw["shortDescription"]),
        "duration_text": strip_html(f"{raw["duration"]} {raw["durationDescription"]}"),
        "lat": lat,
        "lon": lon,
        "pets_allowed": to_bool(raw["arePetsPermitted"]),
    }

def clean_all(raw): #takes whole list and returns only clean hikes
    cleaned = []
    for record in raw:
        hike = clean_hike(record)
        if hike is not None:  #if it is a hike, add to cleaned list
            cleaned.append(hike)
    return cleaned

if __name__ == "__main__":
    with open("data/raw_things.json", "r") as file:
        raw = json.load(file)
    hikes = clean_all(raw)
    with open("data/trails.json", "w") as file:
        json.dump(hikes, file, indent=2)
    print(f"Kept {len(hikes)} of {len(raw)} records")