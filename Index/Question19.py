class MyException(Exception):
    pass

try:
    num = int(input("Enter a number: "))

    if num < 0:
        raise MyException("Negative number is not allowed")

    print("Number:", num)

except MyException as e:
    print("Custom Exception:", e)