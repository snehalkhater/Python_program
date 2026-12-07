def generator_function():
    yield 10
    yield 20
    yield 30
for value in generator_function():
    print(value)