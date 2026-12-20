
from datetime import datetime

def function_logger(func):

    def wrapper(*args, **kwargs):

        # Record function call details
        with open("function_log.txt", "a") as file:
            file.write(
                f"{datetime.now()} - "
                f"Function: {func.__name__}, "
                f"Arguments: {args}, "
                f"Keyword Arguments: {kwargs}\n"
            )

        return func(*args, **kwargs)

    return wrapper


@function_logger
def greet(name):
    print("Hello", name)


@function_logger
def add(a, b):
    print("Sum:", a + b)


# Main program
print("FUNCTION CALL LOGGER")

greet("Arya")
add(10, 20)
greet("Rahul")

print("\nFunction calls recorded in function_log.txt")
