import pandas as pd
import os
from sklearn.preprocessing import LabelEncoder

os.makedirs("data/processed", exist_ok=True)

df = pd.read_csv("data/raw/titanic.csv")

# Drop irrelevant columns
df = df.drop(columns=["Name", "Ticket", "Cabin"])

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])


# Encode categorical variables
le = LabelEncoder()
df["Sex"] = le.fit_transform(df["Sex"])
df["Embarked"] = le.fit_transform(df["Embarked"])

df.to_csv("data/processed/processed.csv", index=False)

print("Preprocessing complete.")
