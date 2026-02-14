import pandas as pd
import pickle
import os

os.makedirs("results", exist_ok=True)

df = pd.read_csv("features/features.csv")

X = df.drop("Survived", axis=1)

with open("models/model.pkl", "rb") as f:
    model = pickle.load(f)

predictions = model.predict(X)

pd.DataFrame(predictions, columns=["Prediction"]).to_csv("results/predictions.csv", index=False)

print("Predictions generated.")
