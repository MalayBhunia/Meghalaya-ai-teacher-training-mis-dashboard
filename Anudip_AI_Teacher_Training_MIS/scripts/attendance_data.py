import pandas as pd
import random
import os

random.seed(42)

# Project data folder
DATA_DIR = "data"

# Read source files
teachers = pd.read_csv(os.path.join(DATA_DIR, "teacher_master.csv"))
batches = pd.read_csv(os.path.join(DATA_DIR, "batch_master.csv"))

# Convert batch dates
batches["Start_Date"] = pd.to_datetime(batches["Start_Date"])

# Create batch start-date lookup
batch_dates = dict(zip(batches["Batch_ID"], batches["Start_Date"]))

attendance_records = []
log_number = 1

# Generate 5 attendance records per teacher
for _, teacher in teachers.iterrows():

    teacher_id = teacher["Teacher_ID"]
    batch_id = teacher["Batch_ID"]

    # Use assigned batch date when available
    if pd.notna(batch_id) and batch_id in batch_dates:
        start_date = batch_dates[batch_id]
    else:
        # Default schedule for teachers without batch allocation
        start_date = pd.Timestamp("2026-01-05")

    for day in range(1, 6):

        # Non-mobilized teachers are marked absent
        if teacher["Mobilization_Status"] == "Mobilized":
            attendance_status = random.choices(
                ["Present", "Absent"],
                weights=[85, 15]
            )[0]
        else:
            attendance_status = "Absent"

        session_date = start_date + pd.Timedelta(days=day - 1)

        attendance_records.append({
            "Log_ID": f"LOG-{log_number:06d}",
            "Teacher_ID": teacher_id,
            "Batch_ID": batch_id,
            "Session_Day": f"Day {day}",
            "Session_Date": session_date.strftime("%Y-%m-%d"),
            "Attendance_Status": attendance_status
        })

        log_number += 1

# Create DataFrame
attendance_df = pd.DataFrame(attendance_records)

# Save CSV
output_path = os.path.join(DATA_DIR, "attendance_log.csv")
attendance_df.to_csv(output_path, index=False)

# Display summary
print("Attendance Log created successfully!")
print("Total Records:", len(attendance_df))
print("\nAttendance Summary:")
print(attendance_df["Attendance_Status"].value_counts())
print("\nSaved at:", output_path)
