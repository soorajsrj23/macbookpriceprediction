# ============================================================
# 03_cleaning_notebook.ipynb
# Used MacBook Dataset Cleaning Notebook
# ============================================================

import pandas as pd
import numpy as np
import re

print("📌 Notebook Started — Cleaning Raw MacBook Dataset")
# Load raw scraped file
df = pd.read_csv("Data/Raw/used_macbooks_kerala_full.csv")

print("Raw dataset shape:", df.shape)
df.head()

df.drop_duplicates(inplace=True)
print("After removing duplicates:", df.shape)


# Convert price like "₹ 55,000" → 55000 (float)

df["Price_Rs"] = (
    df["Price_Rs"]
    .astype(str)
    .str.replace("₹", "", regex=False)
    .str.replace(",", "")
    .str.extract(r'(\d+)')
    .astype(float)
)

df["Price_Rs"].head()

def extract_ram(title):
    if not title:
        return None
    m = re.search(r'(\d{1,2})\s?gb', title.lower())
    if m:
        return int(m.group(1))
    return None

df["RAM_GB"] = df["Title"].apply(extract_ram)

df[["Title", "RAM_GB"]].head()



def extract_ram(title):
    if not title:
        return None
    m = re.search(r'(\d{1,2})\s?gb', title.lower())
    if m:
        return int(m.group(1))
    return None

df["RAM_GB"] = df["Title"].apply(extract_ram)

df[["Title", "RAM_GB"]].head()




def extract_ssd(title):
    if not title:
        return None
    
    # Case 1: 256GB, 512GB, 1024GB
    gb_match = re.search(r'(\d{3,4})\s?gb', title.lower())
    if gb_match:
        return int(gb_match.group(1))
    
    # Case 2: 1TB, 2TB → convert to GB
    tb_match = re.search(r'(\d)\s?tb', title.lower())
    if tb_match:
        return int(tb_match.group(1)) * 1024

    return None

df["SSD_GB"] = df["Title"].apply(extract_ssd)

df[["Title", "SSD_GB"]].head()




def extract_year(title):
    if not title:
        return None
    m = re.search(r'20(1[5-9]|2[0-5])', title)
    return int(m.group()) if m else None

df["Year"] = df["Title"].apply(extract_year)

df[["Title", "Year"]].head()



def extract_model(title):
    t = title.lower()

    if "air" in t:
        return "MacBook Air"
    if "pro" in t:
        return "MacBook Pro"
    if "m1" in t:
        return "MacBook M1"
    if "m2" in t:
        return "MacBook M2"
    
    return "Unknown"

df["Model"] = df["Title"].apply(extract_model)

df[["Title", "Model"]].head()


df["Location"] = (
    df["Location"]
    .astype(str)
    .str.replace("Kerala", "", regex=False)
    .str.strip()
)

df["Location"].head()


# Remove unrealistic price entries
df = df[(df["Price_Rs"] > 10000) & (df["Price_Rs"] < 300000)]

# Remove rows where RAM/SSD could not be extracted
df = df.dropna(subset=["RAM_GB", "SSD_GB"])

# Fill missing year or model if needed
df["Year"] = df["Year"].fillna(df["Year"].median())
df["Model"] = df["Model"].replace("Unknown", np.nan)
df["Model"] = df["Model"].fillna("MacBook")

print("After cleaning:", df.shape)




df.to_csv("Data/cleaned/used_macbooks_cleaned.csv", index=False)
print("✅ Cleaned file saved to ../data/cleaned/used_macbooks_cleaned.csv")
