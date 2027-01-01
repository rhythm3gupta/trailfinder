#to load the raw file and counting every activity conataining "hik"
import json
from collections import Counter

with open("data/raw_things.json", "r") as file:
    records = json.load(file)

print(len(records))
print(records[0]["title"])
print(records[0]["activities"])

counts = Counter()
for record in records:
    for activity in record["activities"]:
        if "hik" in activity["name"].lower():
            counts[activity["name"]] += 1

for name, count in counts.most_common():
    print(count, name)


