def find_total_distance(instruction):
    pattern = "roygbv"
    index = 0
    distance = 0

    for colour in instruction:

        if colour == pattern[index]:
            distance += 6
            continue

        steps = 0
        while True:
            steps += 1
            index = (index + 1) % 6

            if colour == pattern[index]:
                distance += steps
                break

    return distance

def find_optimal_program():
    return "".join(["roygbv"[i] * open("day2_input.txt").read().count("roygbv"[i]) for i in [0, 5, 4, 3, 2, 1]])

print("Total distance: ", find_total_distance(open(0).read()))
print("Distance after rearrange: ", find_total_distance(find_optimal_program()))