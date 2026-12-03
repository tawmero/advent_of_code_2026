forest = open("day3_input.txt").readlines()

squares = 0

for row_index, row in enumerate(forest):
    for cell_index, cell in enumerate(row):
        if cell != "#":
            continue

        maximum_distance = min(len(forest) - row_index, len(row) - cell_index)
        for distance in range(1, maximum_distance):
            #  top right corner               bottom left corner                          bottom right corner
            if row[cell_index + distance] == forest[row_index + distance][cell_index] == forest[row_index + distance][cell_index + distance] == "#":
                squares += 1

print("Found squares: ", squares)