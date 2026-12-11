import pandas as pd
import random
import os

random.seed(42)

# Load existing master data
schools = pd.read_csv("data/school_master.csv")
batches = pd.read_csv("data/batch_master.csv")

first_names = [
    "Amit", "Rahul", "Priya", "Anjali", "Riya",
    "Sanjay", "Neha", "Arun", "Rohit", "Pooja",
    "David", "John", "Mary", "Grace", "Daniel",
    "Samuel", "Rina", "Sunita", "Mohan", "Kiran"
]

last_names = [
    "Sharma", "Das", "Singh", "Roy", "Kumar",
    "Khongwir", "Lyngdoh", "Nongrum", "Marak",
    "Sangma", "Dkhar", "Mawlong", "Rymbai"
]

subjects = [
    "Mathematics", "Science", "English",
    "Social Science", "Computer Science",
    "Physics", "Biology"
]

genders = ["Male", "Female"]
mobilization_statuses = ["Mobilized", "Pending", "Declined"]

teacher_data = []

for i in range(1, 8501):

    school = schools.sample(1).iloc[0]

    district = school["District_Name"]
    school_code = school["School_Code"]

    # Select a batch from the same district
    district_batches = batches[
        batches["District_Name"] == district
    ]

    batch = district_batches.sample(1).iloc[0]

    mobilization = random.choice(mobilization_statuses)

    batch_id = (
        batch["Batch_ID"]
        if mobilization == "Mobilized"
        else ""
    )

    pre_score = random.randint(25, 65)
    post_score = min(100, pre_score + random.randint(5, 35))

    teacher_data.append({
        "Teacher_ID": f"TCH-{10000 + i}",
        "Teacher_Name": (
            random.choice(first_names) + " " +
            random.choice(last_names)
        ),
        "Gender": random.choice(genders),
        "Subject_Taught": random.choice(subjects),
        "School_Code": school_code,
        "School_Name": "",
        "District_Name":"",
        "Mobilization_Status": mobilization,
        "Batch_ID": batch_id,
        "Days_Attended": 0,
        "Attendance_%": 0,
        "Training_Completion_Status": "",
        "Pre_Training_Score": pre_score,
        "Post_Training_Score": post_score
    })

df = pd.DataFrame(teacher_data)
df.to_csv("data/teacher_master.csv",index=False)