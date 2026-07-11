import joblib
import pandas as pd
from modules.feature_extractor import extract_features

# Model Load
model = joblib.load("models/phishing_model.pkl")


def predict_url(url):
    features = extract_features(url)

    df = pd.DataFrame([features])

    prediction = model.predict(df)[0]

    probability = model.predict_proba(df)[0]

    confidence = round(max(probability) * 100, 2)

    if prediction == 1:
        result = "🟢 Safe Website"
    else:
        result = "🔴 Phishing Website"

    return result, confidence