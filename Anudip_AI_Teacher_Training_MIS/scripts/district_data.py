import pandas as pd
import os

districts = [
    "East Khasi Hills",
    "West Khasi Hills",
    "South West Khasi Hills",
    "Ri-Bhoi",
    "Eastern West Khasi Hills",
    "East Jaintia Hills",
    "West Jaintia Hills"
]

district_data = []

for i, district in enumerate(districts, start=1):

    district_data.append({
        "District_ID": f"DIST-{i:02d}",
        "District_Name": district
    })

df = pd.DataFrame(district_data)

print("District master data created successfully!")
print(df)

os.makedirs("data", exist_ok=True)

df.to_csv(
    "data/district_master.csv",
    index=False
)
