ractangle = {
    "width": 7,
    "height": 6,
    "color": "blue",
    "cords": [[0, 6], [7, 0]]
}

print(ractangle["cords"][0])
print(ractangle.get("area"))
print(ractangle.get("color"))
if ractangle.get("area") == None:
    ractangle["area"] = ractangle["width"]*ractangle["height"]
print(ractangle["area"])