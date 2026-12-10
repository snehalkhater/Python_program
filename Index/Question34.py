def outer(a, b):

    def inner():
        return a + b

    result = inner()

    return result + 5

ans = outer(10, 20)

print("Final Addition:", ans)