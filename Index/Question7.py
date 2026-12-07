string = input("Enter a string : ")
result = " "
for ch in string:
    if ch.lower() not in  "aeiou":
        result = result + ch
print("String after removing vowels:",result)