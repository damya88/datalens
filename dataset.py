import csv


def load_dataset(file_path):
    # Read the CSV file and keep each row as a dictionary
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        headers = reader.fieldnames
        rows = list(reader)

    if not headers or not rows:
        raise ValueError("The CSV file is empty")

    return headers, rows


def get_numeric_columns(headers, rows):
    numeric_columns = []

    # Check which columns contain numerical values
    for column in headers:
        values = []

        for row in rows:
            value = row[column].strip()

            if value != "":
                try:
                    float(value)
                except ValueError:
                    break
        else:
            if any(row[column].strip() != "" for row in rows):
                numeric_columns.append(column)

    return numeric_columns


def extract_column_data(column, rows):
    numbers = []

    # Convert the selected column into a list of numbers
    for row in rows:
        value = row[column].strip()

        if value != "":
            numbers.append(float(value))

    if not numbers:
        raise ValueError("This column contains no numerical data")

    return numbers