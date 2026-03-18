def change_cord(y1, x1, x2, y2, dict):
    dict["cord"] = [[x1, y1], [x2, y2]]
    dict["width"] = abs(x1-x2)
    dict["height"] = abs(y1-y2)
    return dict

figures = [
    {"width": 7, "height": 4, "color": "blue", "cord": [[0, 4], [7, 0]]},
    {"width": 17, "height": 14, "color": "blue", "cord": [[0, 14], [17, 0]]}
]

for figures in figures:
    print(figures["cord"])

