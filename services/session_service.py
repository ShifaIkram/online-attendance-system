import random
import threading
import time
from datetime import datetime

from config import DEFAULT_SESSION_DURATION, PIN_ROTATION_SECONDS


session_state = {
    "active": False,
    "subject": "",
    "session_id": "",
    "start_time": 0,
    "duration": DEFAULT_SESSION_DURATION,
    "pin": "0000",
    "present_students": {},
}


def pin_rotator():
    # Keep rotating the attendance PIN while a session is active.
    while True:
        if session_state["active"]:
            session_state["pin"] = str(random.randint(1000, 9999))
        time.sleep(PIN_ROTATION_SECONDS)


def start_pin_rotator():
    thread = threading.Thread(target=pin_rotator, daemon=True)
    thread.start()
    return thread


def start_session(subject, duration):
    session_state["active"] = True
    session_state["subject"] = subject
    session_state["duration"] = duration
    session_state["session_id"] = datetime.now().strftime("%Y%m%d_%H%M%S")
    session_state["start_time"] = time.time()
    session_state["pin"] = str(random.randint(1000, 9999))
    session_state["present_students"] = {}


def end_session():
    session_state["active"] = False
    session_state["pin"] = "0000"
