import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import os

# ----------------------------
# Load Dataset
# ----------------------------
df = pd.read_csv("dataset/phishing_urls.csv", sep="\t")

print("Dataset Loaded Successfully!")
print(df.head())

# ----------------------------
# Prepare Features and Labels
# ----------------------------

X = df.drop(["Domain", "Label"], axis=1)
y = df["Label"]

# ----------------------------
# Train Test Split
# ----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ----------------------------
# Train Model
# ----------------------------

print("\nTraining Random Forest Model...\n")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# ----------------------------
# Test Accuracy
# ----------------------------

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print(f"Model Accuracy: {accuracy*100:.2f}%")

# ----------------------------
# Save Model
# ----------------------------

os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/phishing_model.pkl")

print("\nModel Saved Successfully!")
print("Location : models/phishing_model.pkl")