mapping = {
    "r" : 6,
    "o" : 1,
    "y" : 2,
    "g" : 3,
    "b" : 4,
    "v" : 5
}


if __name__ == "__main__":

    
    with open("day2/input.txt") as f:
        lines = f.readlines()


    program = lines[0].strip()
    counter = {}
    for p in program:
        if p not in counter:
            counter[p] = 0
        counter[p] += 1
    totalDist = 0

    previousOrder = 6
    sortedMapping = dict(sorted(mapping.items(), key=lambda x: x[1], reverse=True))

    for k in sortedMapping:
        if k in counter:
            totalDist += (6 - (previousOrder - mapping[k])) + 6 * (counter[k] - 1)
            previousOrder = mapping[k]
    print(totalDist)