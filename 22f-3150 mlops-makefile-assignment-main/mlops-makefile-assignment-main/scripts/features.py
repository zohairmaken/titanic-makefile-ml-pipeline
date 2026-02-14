import pandas as pd
import os

os.makedirs("features", exist_ok=True)

df = pd.read_csv("data/processed/processed.csv")

# Create new feature: FamilySize
df["FamilySize"] = df["SibSp"] + df["Parch"] + 1

# Optional feature selection
selected_features = df.drop(columns=["PassengerId"])

selected_features.to_csv("features/features.csv", index=False)

print("Feature engineering complete.")
