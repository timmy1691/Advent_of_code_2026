mapping = {
    "r" : 0,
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
    print(program)

    currentCount = 0
    previousVal = 0
    for p in program:

        currentval = mapping[p]
        if currentval > previousVal:
            newadd = currentval - previousVal
        elif currentval < previousVal:
            newadd = 6 - (previousVal - currentval)
        else:
            newadd = 6
        # print(newadd)

        previousVal = currentval
        currentCount += newadd
        
    print(currentCount)