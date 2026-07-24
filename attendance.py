import csv
import os
from datetime import datetime


attendance_file = "attendance.csv"


def mark_attendance(name):
    name = name.title()

    # Current date and time
    now = datetime.now()

    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")


    # Check duplicate entry
    if os.path.exists(attendance_file):

        with open(attendance_file, "r") as file:
            data = file.readlines()

            for line in data:
                if name.lower() in line.lower() and date in line:
                    return


    # Save attendance
    with open(attendance_file, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            name,
            date,
            time
        ])


    print(f"Attendance Marked: {name}")


# Test
mark_attendance("Akanksha")