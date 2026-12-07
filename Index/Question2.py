def sum_squares(n):
    total=0
    for i in range(1, n + 1):
        total += i * i
    return total
n= int(input("Enter Number: "))
print("Sum of squares = ",sum_squares(n))
