def squareTime(n):
    iteration  = 0
    for i in range(1,n+1):
        for j in range(1,n+1):
            print("|",end=" ")
            iteration += 1
        print()

    print(f"When n = {n} the number of iteration = {iteration}")

squareTime(3)
squareTime(5)
squareTime(6)
squareTime(125)
