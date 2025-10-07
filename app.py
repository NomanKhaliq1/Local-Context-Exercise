def greet_user():
    name = "Ali"
    return f"Hello, {name}!"

print("Exercise 1 Output:", greet_user())


def add_numbers(a, b):
    total = a + b
    return total

print("Exercise 2 Output:", add_numbers(5, 7))


def average_of_three(x, y, z):
    avg = (x + y + z) / 3
    return avg

print("Exercise 3 Output:", average_of_three(10, 20, 30))


name = "I am Global"

def test_scope():
    name = "I am Local"
    print("Inside Function:", name)

print("Exercise 4 Output:")
test_scope()
print("Outside Function:", name)


counter = 0

def increase_counter():
    global counter
    counter += 1
    return counter

print("Exercise 5 Output:")
print("First Call  ->", increase_counter())
print("Second Call ->", increase_counter())
print("Third Call  ->", increase_counter())
