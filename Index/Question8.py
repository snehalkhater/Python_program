string = input("Enter a string : ")
print("Characters at even indexes : ")
for i in range(0, len(string), 2):
    print(string[i])