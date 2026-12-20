
import csv
import json

def csv_to_json(csv_file, json_file):
    data = []

    try:
        with open(csv_file, 'r', newline='') as file:
            reader = csv.DictReader(file)

            for row in reader:
                data.append(row)

        with open(json_file, 'w') as file:
            json.dump(data, file, indent=4)

        print("CSV file successfully converted to JSON!")

    except FileNotFoundError:
        print("Error: CSV file not found.")

    except Exception as e:
        print("Error:", e)


# Main program
csv_file = input("Enter CSV filename: ")
json_file = input("Enter JSON filename: ")

csv_to_json(csv_file, json_file)
