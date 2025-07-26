rivers = {
    "nile":"egypt",
    "lee":"hertfordshire",
    "seine":"paris",
    "thames":"london"
}
for river, place in rivers.items():
    print (f"the {river.title()} runs through {place.title()}")
for river in set(rivers.keys()):
    print (f"{river}")
for place in rivers.values():
    print (f"{place.title()}")

