x = 10
def outer():
    y = 20
    def inner():
        global x
        nonlocal y
        x = x + 5
        y = y + 5
    inner()
    print("Inside function x:", x)
    print("Inside function y:", y)
outer()
print("Global x:", x)