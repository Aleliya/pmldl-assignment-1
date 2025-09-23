import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

df = pd.read_csv("code/datasets/student-mat.csv", sep=";")

#turn the final G3 grade into a binary class (passed/failed)
df["pass"] = df["G3"].apply(lambda x: 1 if x >= 10 else 0)

X = df[["age", "Medu", "Fedu", "studytime", "failures", "absences"]]
y = df["pass"]

#train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/student_model.pkl")
print("The model is saved in models/student_model.pkl")
