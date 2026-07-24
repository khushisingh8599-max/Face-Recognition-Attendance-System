# Smart Attendance System

A simple face recognition-based attendance system built using Python, OpenCV, and InsightFace. The project detects registered faces through a webcam and records attendance automatically with the current date and time.

## Features

- Face registration
- Face recognition using InsightFace
- Automatic attendance marking
- Real-time webcam detection
- Attendance saved in CSV format
- Supports multiple registered users

## Built With

- Python
- OpenCV
- InsightFace
- NumPy

## Project Structure

```
Smart attendence system/
├── app.py
├── register.py
├── create_embeddings.py
├── recognize.py
├── attendance.py
├── camera_test.py
├── test_insightface.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Getting Started

1. Clone this repository.

```bash
git clone <repository-url>
```

2. Install the required packages.

```bash
pip install -r requirements.txt
```

3. Register a user's face.

```bash
python register.py
```

4. Generate face embeddings.

```bash
python create_embeddings.py
```

5. Start the attendance system.

```bash
python recognize.py
```

## Privacy

To keep personal data private, the following files are excluded from this repository:

- `faces/`
- `face_database.pkl`
- `attendance.csv`
- `venv/`
- `__pycache__/`

If you want to use this project, register your own face and generate a new face database before running the recognition system.

## Future Scope

Some improvements that can be added in the future:

- Liveness detection
- Anti-spoofing
- MySQL or SQLite database support
- GUI dashboard
- Excel export
- Email notifications

