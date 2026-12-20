"""Load and save records in CSV format."""
import csv

def load_records(path):
    """Return the records in the CSV file at path, skip rows whose numbers cannot be converted."""
    records = []

    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                row["seats"] = int(row["seats"])
                row["booked"] = int(row["booked"])
            except ValueError:
                continue
            records.append(row)
    return records