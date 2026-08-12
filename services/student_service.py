import json

from config import STUDENT_DB_FILE


def load_students():
    STUDENT_DB_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not STUDENT_DB_FILE.exists():
        default_data = {"101": "John Doe", "102": "Jane Smith"}
        save_students(default_data)
        return default_data

    with STUDENT_DB_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_students(data):
    STUDENT_DB_FILE.parent.mkdir(parents=True, exist_ok=True)

    with STUDENT_DB_FILE.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
