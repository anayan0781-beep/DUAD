
import csv
from pathlib import Path


def export_to_csv(students):
    if not students:
        print("No students to export.")
        return

    csv_file = Path("students.csv")

    fieldnames = [
        "name",
        "section",
        "spanish",
        "english",
        "social_studies",
        "science"
    ]

    with csv_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(students)

    print("Students exported successfully!")



def import_from_csv(students):
    csv_file = Path("students.csv")

    if not csv_file.exists():
        print("CSV file not found.")
        return

    with csv_file.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            student = {
                "name": row["name"],
                "section": row["section"],
                "spanish": float(row["spanish"]),
                "english": float(row["english"]),
                "social_studies": float(row["social_studies"]),
                "science": float(row["science"])
            }

            already_exists = any(
                existing["name"].lower() == student["name"].lower()
                and existing["section"].lower() == student["section"].lower()
                for existing in students
            )

            if not already_exists:
                students.append(student)

    print("Students imported successfully!")
