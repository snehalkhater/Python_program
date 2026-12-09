import threading
import time
import math

num = int(input("Enter a number: "))

def square():
    print("Square:", num * num)

def factorial():
    print("Factorial:", math.factorial(num))

start = time.time()

t1 = threading.Thread(target=square)
t2 = threading.Thread(target=factorial)

t1.start()
t2.start()

t1.join()
t2.join()

end = time.time()

print("Total time:", end - start, "seconds")