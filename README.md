# Online Attendance System

A Flask-based online attendance system for classroom attendance over a local Wi-Fi/mobile-hotspot network.

## Features

- Teacher dashboard
- Student ID verification
- Rotating attendance PIN
- Live dashboard updates
- Device cookie lock
- Manual attendance override
- Excel export
- Attendance history
- JSON student database
- CSV attendance records

## Structure

```text
online-attendance-system/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
├── routes/
├── services/
├── templates/
└── static/
    ├── css/
    └── js/
```

## Run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Teacher dashboard:

```text
http://localhost:5000/teacher
```

Students on the same network can use:

```text
http://<teacher-computer-ip>:5000
```

Do not commit real student information or real attendance records to a public GitHub repository.
