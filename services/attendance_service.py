import csv
from datetime import datetime

from config import ATTENDANCE_CSV_FILE


CSV_HEADERS = [
    "Timestamp",
    "Session ID",
    "Subject",
    "Student ID",
    "Student Name",
    "Status",
    "Receipt ID",
]


def initialize_csv():
    ATTENDANCE_CSV_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not ATTENDANCE_CSV_FILE.exists():
        with ATTENDANCE_CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(CSV_HEADERS)


def log_to_csv(sid, subject, student_id, student_name, status, receipt_id="-"):
    initialize_csv()

    with ATTENDANCE_CSV_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        timestamp_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        writer.writerow([
            timestamp_now,
            sid,
            subject,
            student_id,
            student_name,
            status,
            receipt_id,
        ])
