#twelfth task
import json
from pathlib import Path

DATA_PATH = Path(__file__).parent / "records.json"


def load_records():
    """Load records from the JSON file, return an empty list if it is missing."""
    try:
        with DATA_PATH.open("r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_records(records):
    """Save the list of record dictionaries to the JSON file."""
    with DATA_PATH.open("w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=4)


def read_value():
    """Ask for a response time until it is valid, return None if user enters q."""
    while True:
        text = input("response time in ms (or 'q' to cancel): ").strip()
        if text.lower() == "q":
            return None
        try:
            value = float(text)
        except ValueError:
            print("This is not a number, try again!")
            continue
        # this check also rejects "nan" and "inf", because float() accepts them
        if 0 <= value < float("inf"):
            return value
        print("Response time must be zero or a positive number!")


def collect_record():
    """Ask for five fields and return a new record, or None if user cancels."""
    name = input("account name (or 'q' to cancel): ").strip()
    while name == "":
        print("Name cannot be empty!")
        name = input("account name (or 'q' to cancel): ").strip()
    if name.lower() == "q":
        return None

    category = input("category (web/mobile): ").strip()
    status = input("status (success/failed): ").strip()
    value = read_value()
    if value is None:
        return None
    code = input("code: ").strip()

    return {
        "name": name,
        "category": category,
        "status": status,
        "value": value,
        "code": code,
    }


def calculate_summary(records):
    """Return count, total, average, min and max, or None for an empty list."""
    if not records:
        return None
    values = [record["value"] for record in records]
    return {
        "count": len(values),
        "total": sum(values),
        "average": sum(values) / len(values),
        "minimum": min(values),
        "maximum": max(values),
    }


def display_summary(summary):
    """Print the summary, or a message if there are no records."""
    print("\n=== Login Attempts Summary ===")
    if summary is None:
        print("No records available")
        return
    print(f"Total records: {summary['count']}")
    print(f"Total response time: {summary['total']:.2f} ms")
    print(f"Average response time: {summary['average']:.2f} ms")
    print(f"Minimum response time: {summary['minimum']:.2f} ms")
    print(f"Maximum response time: {summary['maximum']:.2f} ms")


def main():
    """Load records, let the user add one, save it and show the summary."""
    records = load_records()
    print(f"Loaded records: {len(records)}")

    new_record = collect_record()
    if new_record is None:
        print("Cancelled, nothing was added.")
    else:
        records.append(new_record)
        save_records(records)
        print(f"Record {new_record['code']} was saved.")

    display_summary(calculate_summary(records))


if __name__ == "__main__":
    main()
