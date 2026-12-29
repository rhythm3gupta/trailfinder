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