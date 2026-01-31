import pandas as pd

columns = [
    "age", "sex", "cp", "trestbps", "chol",
    "fbs", "restecg", "thalach", "exang",
    "oldpeak", "slope", "ca", "thal", "target"
]

df = pd.read_csv(
    "heart/processed.cleveland.data",
    names=columns,
    na_values="?"
)

df.to_csv("heart/heart.csv", index=False)

print("CSV created successfully: heart/heart.csv")

