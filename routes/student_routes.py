import time
import uuid
from datetime import datetime

from flask import Blueprint, jsonify, make_response, render_template, request

from services.attendance_service import log_to_csv
from services.session_service import session_state
from services.student_service import load_students


student_bp = Blueprint("student", __name__)


@student_bp.route("/")
def student_page():
    if not session_state["active"]:
        return render_template("message.html", title="Attendance System", message="No active attendance session right now.")
    return render_template("student.html")

@student_bp.route("/api/mark", methods=["POST"])
def api_mark():
    data = request.json
    student_id = data.get('student_id')
    pin = data.get('pin')

    if not session_state["active"]:
        return jsonify({"success": False, "message": "No active session."})

    elapsed_time = time.time() - session_state["start_time"]
    if elapsed_time > session_state["duration"]:
        return jsonify({"success": False, "message": "Session time has expired!"})

    if pin != session_state["pin"]:
        return jsonify({"success": False, "message": "Invalid PIN! Enter the correct PIN."})

    if request.cookies.get('att_device_locked') == 'true':
        return jsonify({"success": False, "message": "This device has already been used to mark attendance!"})

    students = load_students()
    if student_id not in students:
        return jsonify({"success": False, "message": "Student ID not registered."})

    if student_id in session_state["present_students"]:
        return jsonify({"success": False, "message": "You have already been marked present!"})

    student_name = students[student_id]
    receipt_id = f"REC-{uuid.uuid4().hex[:8].upper()}"
    timestamp_now = datetime.now().strftime("%H:%M:%S")

    session_state["present_students"][student_id] = {
        "name": student_name,
        "receipt": receipt_id,
        "time": timestamp_now
    }

    log_to_csv(session_state["session_id"], session_state["subject"], student_id, student_name, "Present", receipt_id)

    resp = make_response(jsonify({
        "success": True,
        "message": "Successfully marked!",
        "name": student_name,
        "subject": session_state["subject"],
        "time": timestamp_now,
        "receipt": receipt_id
    }))
    resp.set_cookie('att_device_locked', 'true', max_age=3600)
    return resp
