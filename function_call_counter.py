
# Function Call Counter Using Decorators

def call_counter(func):

    count = 0

    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1

        print(f"Function called {count} time(s)")

        return func(*args, **kwargs)

    return wrapper


@call_counter
def greet(name):
    print("Hello", name)


@call_counter
def add(a, b):
    print("Sum:", a + b)


# Main program
print("FUNCTION CALL COUNTER")

greet("Arya")
greet("Rahul")
greet("Priya")

add(10, 20)
add(30, 40)
