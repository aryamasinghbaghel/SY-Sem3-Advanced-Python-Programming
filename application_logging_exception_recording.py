
import logging

# Configure logging
logging.basicConfig(
    filename="application.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def divide_numbers(a, b):
    try:
        logging.info("Division operation started")

        result = a / b

        logging.info("Division successful")
        return result

    except ZeroDivisionError:
        logging.exception("Error: Division by zero")
        return None

    except Exception:
        logging.exception("An unexpected error occurred")
        return None


def main():
    print("APPLICATION LOGGING AND EXCEPTION RECORDING")

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        result = divide_numbers(num1, num2)

        if result is not None:
            print("Result:", result)
        else:
            print("Operation failed. Check application.log")

    except ValueError:
        logging.exception("Invalid input entered")
        print("Please enter valid numeric values.")

    finally:
        logging.info("Application execution completed")


if __name__ == "__main__":
    main()
