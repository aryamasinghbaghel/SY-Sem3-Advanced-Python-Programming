
# File Line Counter and First Two Lines Extractor

filename = input("Enter the filename: ")

try:
    with open(filename, "r") as file:
        lines = file.readlines()

    # Count total lines
    total_lines = len(lines)

    print("\nTotal number of lines:", total_lines)

    # Display first two lines
    print("\nFirst two lines:")

    for line in lines[:2]:
        print(line.strip())

except FileNotFoundError:
    print("Error: File not found!")

except Exception as e:
    print("An error occurred:", e)
