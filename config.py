from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

STUDENT_DB_FILE = DATA_DIR / "registered_students.json"
ATTENDANCE_CSV_FILE = DATA_DIR / "attendance_records.csv"

HOST_IP = "0.0.0.0"
PORT = 5000

PIN_ROTATION_SECONDS = 30
DEFAULT_SESSION_DURATION = 120
