import csv


def load_csv_data(filename: str) -> list[list[str]]:
    """Load NOAA data from a CSV file and return its rows."""
    with open(filename, "r", encoding="utf-8") as file:
        return list(csv.reader(file))
