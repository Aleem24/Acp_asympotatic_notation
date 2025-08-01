def print_numbers(n):
    iteration = 0
    for i in range(1,n+1):
        print(i,end=",")
        iteration += 1

    print(f"Total iteration taken by the code to print number upto {n} iteration = {iteration}")

print_numbers(2)
print_numbers(20)
print_numbers(200)

large_number =  10*10000
print_numbers(large_number)
