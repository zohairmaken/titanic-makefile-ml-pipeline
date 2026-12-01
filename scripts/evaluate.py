import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


df = pd.read_csv("features/features.csv")
y_true = df["Survived"]

predictions = pd.read_csv("results/predictions.csv")["Prediction"]

accuracy = accuracy_score(y_true, predictions)
precision = precision_score(y_true, predictions)
recall = recall_score(y_true, predictions)
f1 = f1_score(y_true, predictions)

with open("results/metrics.txt", "w") as f:
    f.write(f"Accuracy: {accuracy}\n")
    f.write(f"Precision: {precision}\n")
    f.write(f"Recall: {recall}\n")
    f.write(f"F1 Score: {f1}\n")

print("Evaluation complete.")
