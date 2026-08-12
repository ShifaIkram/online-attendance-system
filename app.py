from flask import Flask

from config import HOST_IP, PORT
from routes.student_routes import student_bp
from routes.teacher_routes import teacher_bp
from services.attendance_service import initialize_csv
from services.session_service import start_pin_rotator


def create_app():
    app = Flask(__name__)

    app.register_blueprint(student_bp)
    app.register_blueprint(teacher_bp)

    return app


app = create_app()


def main():
    initialize_csv()
    start_pin_rotator()

    print("\n=== COLLEGE ATTENDANCE SYSTEM (WiFi Proximity + Anti-Proxy) ===")
    print("IMPORTANT: Turn on your laptop's Mobile Hotspot!")
    print(f"Teacher Dashboard: http://localhost:{PORT}/teacher")
    print(f"Student Link (Drop in WhatsApp): http://192.168.137.1:{PORT}")
    print(f"View History: http://localhost:{PORT}/history")
    print("\nStarting Web Server... (Do not close this window)\n")

    app.run(host=HOST_IP, port=PORT, debug=False)


if __name__ == "__main__":
    main()
