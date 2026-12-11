import pandas as pd
import random
import os

random.seed(42)

DATA_DIR = "data"

# Read source files
schools = pd.read_csv(
    os.path.join(DATA_DIR, "school_master.csv")
)

teachers = pd.read_csv(
    os.path.join(DATA_DIR, "teacher_master.csv")
)

# Count completed teachers in each school
completed_teachers = teachers[
    teachers["Training_Completion_Status"] == "Completed"
]

teacher_counts = completed_teachers.groupby(
    "School_Code"
).size().to_dict()

outreach_records = []

for index, school in schools.iterrows():

    school_code = school["School_Code"]
    trained_teachers = teacher_counts.get(school_code, 0)

    # Generate realistic dummy student outreach
    if trained_teachers > 0:
        students_reached = random.randint(
            150, 350
        ) * trained_teachers
    else:
        students_reached = 0

    average_students = (
        round(students_reached / trained_teachers, 2)
        if trained_teachers > 0
        else 0
    )

    outreach_records.append({
        "Outreach_ID": f"OUT-{index + 1:05d}",
        "School_Code": school_code,
        "District_Name": school["District_Name"],
        "Trained_Teachers_Active": trained_teachers,
        "Students_Reached_Actual": students_reached,
        "Avg_Students_Per_Teacher": average_students
    })

# Create DataFrame
outreach_df = pd.DataFrame(outreach_records)

# Save CSV
output_path = os.path.join(
    DATA_DIR, "student_outreach.csv"
)

outreach_df.to_csv(output_path, index=False)

print("Student Outreach Data created successfully!")
print("Total Schools:", len(outreach_df))
print("Total Students Reached:", outreach_df["Students_Reached_Actual"].sum())
print("Total Trained Teachers:", outreach_df["Trained_Teachers_Active"].sum())
print("Saved at:", output_path)
