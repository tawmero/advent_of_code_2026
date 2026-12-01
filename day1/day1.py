from math import prod

frequencies = {}
for number in open(0).read().splitlines():
    frequencies[number] = frequencies.get(number, 0) + 1

print("Answer 1: ", prod([int(a[0]) for a in sorted(frequencies.items(), key=lambda kv: kv[1])[-3:]]))
print("Answer 2: ", prod([int(a[0]) for a in sorted(frequencies.items(), key=lambda kv: kv[1])[:3]]))
