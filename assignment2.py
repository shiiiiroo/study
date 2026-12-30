import json
from pathlib import Path

#first task
current_dir = Path(__file__).parent
records_path = current_dir / "records.txt"

print("=== Task 1 ===")
print("File content: ")
# "with" closes the file automatically, even if an error happens inside the block
with records_path.open("r", encoding="utf-8") as file:
    whole_text = file.read()
print(whole_text.rstrip())

#second task
print("\n=== Task 2 ===")
print("Login attempts log:")
# reading line by line keeps only one line in memory, so it is useful for large files
with records_path.open("r", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(number, line.rstrip())

#third task
print("\n=== Task 3 ===")
with records_path.open("r", encoding="utf-8") as file:
    saved_lines = file.readlines()

print("List length after closing the file:", len(saved_lines))

records = []

for line in saved_lines:
    clean_line = line.strip()
    if not clean_line:
        continue
    name, category, status, value, code = clean_line.split(";")

    record = {
        "name": name.strip(),
        "category": category.strip(),
        "status": status.strip(),
        "value": float(value.strip()),
        "code": code.strip(),
    }
    records.append(record)
print(records)

#fourth task
print("\n=== Task 4 ===")
while True:
    query = input("enter name or category to search (or 'quit' to exit): ").strip().lower()

    if query == "quit":
        print("exit...")
        break
    if query == "":
        print("Search term cannot be empty!")
        continue

    found = False
    with records_path.open("r", encoding="utf-8") as file:
        for line in file:
            if query in line.lower():
                print(line.rstrip())
                found = True
    if not found:
        print("No matching records")

#fifth task
print("\n=== Task 5 ===")
summary_path = current_dir / "summary.txt"

values = [record["value"] for record in records]

# mode "w" creates the file or replaces its old content
with summary_path.open("w", encoding="utf-8") as file:
    file.write("Topic: Cybersecurity - login attempts\n")
    file.write("Unit: milliseconds (ms)\n")
    file.write(f"Number of records: {len(records)}\n")
    file.write(f"Total response time: {sum(values):.2f} ms\n")
    file.write(f"Minimum response time: {min(values):.2f} ms\n")
    file.write(f"Maximum response time: {max(values):.2f} ms\n")

with summary_path.open("r", encoding="utf-8") as file:
    print(file.read().rstrip())

#sixth task
def append_record(record):
    with records_path.open("r", encoding="utf-8") as file:
        old_text = file.read()

    line = (f"{record['name']};{record['category']};{record['status']};"
            f"{record['value']};{record['code']}")

    # mode "a" adds text to the end of the file and keeps the old records
    # mode "w" would delete all old records and leave only the new one
    with records_path.open("a", encoding="utf-8") as file:
        if old_text and not old_text.endswith("\n"):
            file.write("\n")
        file.write(line + "\n")

print("\n=== Task 6 ===")
new_record = {
    "name": input("name: ").strip(),
    "category": input("category (web/mobile): ").strip(),
    "status": input("status (success/failed): ").strip(),
    "value": float(input("response time in ms: ")),
    "code": input("code: ").strip(),
}
append_record(new_record)
records.append(new_record)

print("File after adding the record:")
with records_path.open("r", encoding="utf-8") as file:
    print(file.read().rstrip())

#seventh task
def read_value():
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

print("\n=== Task 7 ===")
name = input("name: ").strip()
category = input("category (web/mobile): ").strip()
status = input("status (success/failed): ").strip()
value = read_value()

if value is None:
    print("Cancelled, the record was not added.")
else:
    code = input("code: ").strip()
    new_record = {
        "name": name,
        "category": category,
        "status": status,
        "value": value,
        "code": code,
    }
    append_record(new_record)
    records.append(new_record)
    print(f"Record {code} with response time {value:.2f} ms was added.")

#eighth task
def calculate_average(total, count):
    try:
        average = total / count
    except ZeroDivisionError:
        print("Cannot calculate an average with zero records")
        return None
    else:
        return average

print("\n=== Task 8 ===")
total = sum(record["value"] for record in records)
print(f"Average for {len(records)} records: {calculate_average(total, len(records)):.2f} ms")
print("Result for 0 records:", calculate_average(0, 0))

#ninth task
def show_file_summary(filename):
    try:
        with (current_dir / filename).open("r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print(f"{filename}: file not found")
    else:
        lines = [line for line in text.splitlines() if line.strip()]
        words = text.split()
        print(f"{filename}: {len(lines)} nonempty lines, about {len(words)} words")

print("\n=== Task 9 ===")
for filename in ["records.txt", "missing_logs.txt", "security_notes.txt"]:
    show_file_summary(filename)

#tenth task
print("\n=== Task 10 ===")
json_path = current_dir / "records.json"

# JSON file is stored on the disk, so the data stays available after the program stops
# (variables are kept only in memory and disappear)
with json_path.open("w", encoding="utf-8") as file:
    json.dump(records, file, ensure_ascii=False, indent=4)

with json_path.open("r", encoding="utf-8") as file:
    restored_records = json.load(file)

for record in restored_records:
    print(record)
print(f"Restored records: {len(restored_records)}")
restored_total = sum(record["value"] for record in restored_records)
print(f"Total response time: {restored_total:.2f} ms")

#eleventh task
print("\n=== Task 11 ===")
username_path = current_dir / "username.json"

try:
    with username_path.open("r", encoding="utf-8") as file:
        username = json.load(file)
except FileNotFoundError:
    username = input("enter your name: ").strip()
    while username == "":
        print("Name cannot be empty!")
        username = input("enter your name: ").strip()
    with username_path.open("w", encoding="utf-8") as file:
        json.dump(username, file, ensure_ascii=False)
    print(f"Nice to meet you, {username}! I will remember your name.")
else:
    print(f"Welcome back to the login monitor, {username}!")
