"""Load and save records in CSV format."""
import csv


def save_records(records,path):
    """Write the flight records to a CSV file, with a header line and one line per flight.
    records: a list of dictionaries with keys in each dictionary: flight, to, seats, booked.
    path: the file to write.
    If records is empty, the file contains only the header line.
    Empty records ({}) are skipped.
    Returns the number of records written.
    """
    fieldnames=["flight", "to", "seats", "booked"]
    count = 0
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f,fieldnames)
        writer.writeheader()
        for record in records:
            if not record:                
                continue
            writer.writerow(record)
            count=count+1
    return count 