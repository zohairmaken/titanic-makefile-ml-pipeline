import os
import requests

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

os.makedirs("data/raw", exist_ok=True)

response = requests.get(url)

with open("data/raw/titanic.csv", "wb") as f:
    f.write(response.content)

print("Dataset downloaded successfully.")
