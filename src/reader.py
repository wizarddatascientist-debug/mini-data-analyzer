import csv

def read_csv(path):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            data = [row for row in reader]
            return data
    except FileNotFoundError:
        print("Error: CSV file not found.")
        return []
