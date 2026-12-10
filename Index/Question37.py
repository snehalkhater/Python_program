list1 = [10, 50, 30, 80, 20]

largest = list1[0]

for i in list1:
    if i > largest:
        largest = i

print("Largest number:", largest)