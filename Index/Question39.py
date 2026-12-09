list1 = [1, 2, 3, 4, 5]
list2 = [6, 7, 8, 9, 10]

new_list = []

for i in list1:
    if i % 2 != 0:
        new_list.append(i)

for i in list2:
    if i % 2 == 0:
        new_list.append(i)

print("New List:", new_list)