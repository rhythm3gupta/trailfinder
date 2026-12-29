hikes = [
    {
        "name": "Snead Farm Loop",
        "park": "Shenandoah",
        "state": "VA",
        "length_km": 5.95,
        "difficulty": "moderate",
        "pets_allowed": True,
        "lat": 38.86,
        "lon": -78.20,
    },
    {
        "name": "Dark Hollow Falls",
        "park": "Shenandoah",
        "state": "VA",
        "length_km": 2.25,
        "difficulty": "moderate",
        "pets_allowed": False,
        "lat": 38.52,
        "lon": -78.43,
    },
    {
        "name": "Stony Man",
        "park": "Shenandoah",
        "state": "VA",
        "length_km": 2.57,
        "difficulty": "easy",
        "pets_allowed": False,
        "lat": 38.59,
        "lon": -78.38,
    },
    {
        "name": "Jordan Pond Path",
        "park": "Acadia",
        "state": "ME",
        "length_km": 5.31,
        "difficulty": None,
        "pets_allowed": True,
        "lat": 44.32,
        "lon": -68.25,
    },
    {
        "name": "Emerald Lake",
        "park": "Rocky Mountain",
        "state": "CO",
        "length_km": 5.79,
        "difficulty": "moderate",
        "pets_allowed": False,
        "lat": 40.31,
        "lon": -105.65,
    },
]

print(len(hikes))

#it filters hikes based on criteria like state, max length and pets allowed. 
def filter_hikes(hikes, state=None, max_km=None, pets=None):
    filtered_hikes = []    #a list containing hikes that satisfy the requirements
    for hike in hikes:
        if state is not None and hike["state"] != state:
            continue
        if max_km is not None and hike["length_km"] > max_km:
            continue
        if pets is not None and hike["pets_allowed"] != pets:
            continue
        filtered_hikes.append(hike)
    return filtered_hikes
  

print(len(filter_hikes(hikes)), "should be 5")
print(len(filter_hikes(hikes, state="VA")), "should be 3")
print(len(filter_hikes(hikes, max_km=3)), "should be 2")
print(len(filter_hikes(hikes, pets=True)), "should be 2")
print(len(filter_hikes(hikes, pets=False)), "should be 3")
print(len(filter_hikes(hikes, state="VA", pets=True)), "should be 1")
print(len(filter_hikes(hikes, max_km=1)), "should be 0")
print(len(filter_hikes(hikes, max_km=0)), "should be 0")

for hike in filter_hikes(hikes, state="VA", pets=True):
    print(hike["name"])
