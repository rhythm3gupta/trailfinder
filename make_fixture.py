import json
import os
from clean import clean_hike, clean_all

with open("data/raw_things.json", "r") as file:
    raws = json.load(file)

good = [r for r in raws if clean_hike(r) is not None]
shen = [r for r in good if r["relatedParks"][0]["parkCode"] == "shen"]
other = [r for r in good if "VA" not in r["relatedParks"][0]["states"]]

pets_yes, pets_no = shen[0], shen[1]
front, two_parks, not_hike, no_coords, no_park = other[:5]

pets_yes["arePetsPermitted"] = "true"
pets_no["arePetsPermitted"] = "false"
front["activities"] = [{"id": "1", "name": "Front-Country Hiking"}]
two_parks["relatedParks"].append(shen[0]["relatedParks"][0])
not_hike["activities"] = [{"id": "2", "name": "Fishing"}]
no_coords["latitude"] = ""
no_park["relatedParks"] = []

sample = [pets_yes, pets_no, front, two_parks, not_hike, no_coords, no_park]
for record in sample:
    record.pop("images", None)      #not used, and they make the file huge

os.makedirs("tests/fixtures", exist_ok=True)
with open("tests/fixtures/sample_things.json", "w") as file:
    json.dump(sample, file, indent=2)

print(len(sample), "records,", len(clean_all(sample)), "survive cleaning")