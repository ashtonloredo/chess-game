letters = ["a", "b", "c", "d", "e", "f", "g", "h"]

y = -210
x = -210
count = 1

with open("coordinates.py", "x") as coordinates:
    coordinates.write("coordinates = {")
    for letter in letters:
        for i in range(8):
            coordinate = f"{letter}{count}"
            count += 1
            coordinates.write(f'\n    "{coordinate}": ({x}, {y}),')
            if count > 8:
                count = 1
                x += 60
            y += 60
        y = -210 
    coordinates.write("\n}")