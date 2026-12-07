n= int(input("Enter a number : "))
previous = 0
for i in range(n):
    current = i 
    print("Current : ", current,
          "previous : " , previous,
          "sum : ",current + previous)
    previous = current