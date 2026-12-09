import threading

def display():
    for i in range(1, 6):
        print("Number:", i)

t1 = threading.Thread(target=display)

t1.start()
t1.join()

print("Task completed")