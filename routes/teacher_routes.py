import io
import os
import uuid
from datetime import datetime

import pandas as pd
from flask import Blueprint, jsonify, redirect, render_template, request, send_file

from config import ATTENDANCE_CSV_FILE, DEFAULT_SESSION_DURATION
from services.attendance_service import log_to_csv
from services.session_service import end_session, session_state, start_session
from services.student_service import load_students


teacher_bp = Blueprint("teacher", __name__)


@teacher_bp.route("/api/teacher/data")
def api_teacher_data():
    students = load_students()
    return jsonify({
        "pin": session_state["pin"],
        "present_students": session_state["present_students"],
        "all_students": students
    })

@teacher_bp.route("/teacher")
def teacher_dashboard():
    students = load_students()
    return render_template(
        "teacher.html",
        session_active=session_state["active"],
        subject=session_state["subject"],
        session_id=session_state["session_id"],
        start_time=session_state["start_time"],
        duration=session_state["duration"],
        pin=session_state["pin"],
        all_students=students,
        present_students=session_state["present_students"]
    )

@teacher_bp.route("/teacher/start", methods=["POST"])
def teacher_start():
    subject = request.form.get("subject")
    duration = int(request.form.get("duration", DEFAULT_SESSION_DURATION))
    start_session(subject, duration)
    return redirect('/teacher')

@teacher_bp.route("/teacher/end")
def teacher_end():
    end_session()
    return render_template(
        "message.html",
        title="Session Ended",
        message="Session ended. Students can no longer mark attendance.",
        link_text="Return to Dashboard",
        link_url="/teacher",
    )

@teacher_bp.route("/teacher/manual", methods=["POST"])
def teacher_manual():
    student_id = request.form.get('student_id')
    students = load_students()
    if (session_state["active"] and student_id in students
            and student_id not in session_state["present_students"]):
        receipt_id = f"MANUAL-{uuid.uuid4().hex[:4].upper()}"
        timestamp_now = datetime.now().strftime("%H:%M:%S")
        session_state["present_students"][student_id] = {
            "name": students[student_id],
            "receipt": receipt_id,
            "time": timestamp_now
        }
        log_to_csv(session_state["session_id"], session_state["subject"], student_id, students[student_id],
                   "Present (Manual)", receipt_id)
    return redirect('/teacher')

@teacher_bp.route("/teacher/export")
def teacher_export():
    try:
        # 1. Prepare a list for our Excel data
        records = []

        # 2. Add students who are PRESENT
        for student_id, data in session_state["present_students"].items():
            status = "Present (Manual)" if "MANUAL" in data["receipt"] else "Present"
            records.append({
                "Student ID": student_id,
                "Student Name": data["name"],
                "Status": status,
                "Time": data["time"],
                "Receipt ID": data["receipt"]
            })

        # 3. Add students who are ABSENT
        all_students = load_students()
        for sid, name in all_students.items():
            if sid not in session_state["present_students"]:
                records.append({
                    "Student ID": sid,
                    "Student Name": name,
                    "Status": "Absent",
                    "Time": "-",
                    "Receipt ID": "-"
                })

        # 4. Check if there is any data to export
        if not records:
            return "No students registered to export."

        # 5. Create DataFrame and Excel file directly in RAM
        df = pd.DataFrame(records)
        output = io.BytesIO()

        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, index=False, sheet_name='Attendance')

        output.seek(0)

        return send_file(
            output,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            download_name=f"Attendance_{session_state['session_id']}.xlsx",
            as_attachment=True
        )
    except Exception as e:
        return f"Error generating Excel: {e}. Make sure 'openpyxl' is installed."

@teacher_bp.route("/history")
def history():
    if not os.path.exists(ATTENDANCE_CSV_FILE):
        return render_template(
            "message.html",
            title="Attendance History",
            message="No history found.",
            link_text="Return to Dashboard",
            link_url="/teacher",
        )

    df = pd.read_csv(ATTENDANCE_CSV_FILE)

    return render_template(
        "history.html",
        columns=df.columns.tolist(),
        records=df.to_dict(orient="records"),
    )

