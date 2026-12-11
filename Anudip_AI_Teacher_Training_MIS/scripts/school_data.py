
import pandas as pd
import random
import os

random.seed(42)

district_blocks = {
    "East Khasi Hills": ["Mylliem", "Mawryngkneng", "Pynursla", "Mawkynrew"],
    "West Khasi Hills": ["Nongstoin", "Mairang", "Mawshynrut"],
    "South West Khasi Hills": ["Mawkyrwat", "Ranikor"],
    "Ri-Bhoi": ["Umsning", "Jirang", "Umling"],
    "Eastern West Khasi Hills": ["Mairang", "Mawthadraishan"],
    "East Jaintia Hills": ["Khliehriat", "Saipung"],
    "West Jaintia Hills": ["Jowai", "Amlarem", "Laskein"]
}

district_codes = {
    "East Khasi Hills": "EKH",
    "West Khasi Hills": "WKH",
    "South West Khasi Hills": "SWK",
    "Ri-Bhoi": "RIB",
    "Eastern West Khasi Hills": "EWK",
    "East Jaintia Hills": "EJH",
    "West Jaintia Hills": "WJH"
}

districts = list(district_blocks.keys())

school_categories = ["Govt", "Govt-Aided"]
school_levels = ["Secondary", "Higher Secondary"]

school_data = []

for i in range(1, 1301):

    district = districts[(i - 1) % 7]
    block = random.choice(district_blocks[district])

    school_data.append({
        "School_Code": f"MEG-{district_codes[district]}-{i:04d}",
        "School_Name": f"{block} Government School {i:04d}",
        "District_Name": district,
        "Block_Name": block,
        "School_Category": random.choice(school_categories),
        "School_Level": random.choice(school_levels),
        "Principal_Contact": f"9{random.randint(100000000, 999999999)}",
        "Target_Teachers_Count": random.randint(4, 9),
        "Trained_Teachers_Count": 0,
        "School_Coverage_Status": "Pending"
    })

df = pd.DataFrame(school_data)

os.makedirs("data", exist_ok=True)

df.to_csv(
    "data/school_master.csv",
    index=False
)

print("School master data created successfully!")
print("Total Schools:", len(df))
print("Total Columns:", len(df.columns))
print("Unique School Codes:", df["School_Code"].nunique())
print(df.head())
