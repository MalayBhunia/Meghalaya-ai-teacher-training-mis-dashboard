import pandas as pd
import random
import os
from datetime import datetime, timedelta

random.seed(42)

districts = [
    "East Khasi Hills",
    "West Khasi Hills",
    "South West Khasi Hills",
    "Ri-Bhoi",
    "Eastern West Khasi Hills",
    "East Jaintia Hills",
    "West Jaintia Hills"
]

training_modes = ["Online", "Offline", "Hybrid"]

trainers = [
    "Amit Sharma",
    "Rahul Das",
    "Priya Singh",
    "Anjali Roy",
    "Sanjay Kumar",
    "Neha Das",
    "Arun Dey",
    "Riya Sharma"
]

batch_data = []

start_date = datetime(2026, 1, 5)

for i in range(1, 29):

    district = districts[(i - 1) // 4]

    batch_start = start_date + timedelta(days=(i - 1) * 5)
    batch_end = batch_start + timedelta(days=4)

    batch_data.append({
        "Batch_ID": f"BATCH-{i:03d}",
        "District_Name": district,
        "Training_Mode": random.choice(training_modes),
        "Trainer_Name": random.choice(trainers),
        "Start_Date": batch_start.strftime("%Y-%m-%d"),
        "End_Date": batch_end.strftime("%Y-%m-%d"),
        "Enrolled_Teachers": 0,
        "Batch_Completion_%": 0
    })

df = pd.DataFrame(batch_data)

os.makedirs("data", exist_ok=True)

df.to_csv(
    "data/batch_master.csv",
    index=False
)

print("Batch master data created successfully!")
print("Total Batches:", len(df))
print("Total Columns:", len(df.columns))
print("Unique Batch IDs:", df["Batch_ID"].nunique())
print(df.head())
