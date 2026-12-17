import csv

def _parse(c) -> list[dict]:
    reader = csv.DictReader(c)
    return [r for r in reader]

def get_csv_from_file(file_name: str) -> list[dict]:
    with open(file_name, 'r') as file:
        return _parse(file)