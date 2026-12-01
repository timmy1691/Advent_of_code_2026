if __name__ == "__main__":

    allInputs = []
    with open("day1/input.txt") as f:
        lines = f.readlines()

    for line in lines:
        allInputs.append(int(line.strip()))


    counter = {}
    for l in allInputs:
        if l not in counter:
            counter[l] = 1
        else:
            counter[l] += 1


    top3 = sorted(counter.items(), key=lambda x: x[1], reverse=True)[:3]
    bot3 = sorted(counter.items(), key=lambda x: x[1])[:3]

    prod = 1
    for i in top3:
        prod *= i[0]

    print(prod)

    prod2 = 1
    for i in bot3:
        prod2 *= i[0]

    print(prod2)