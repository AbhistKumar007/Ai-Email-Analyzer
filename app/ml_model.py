
import pandas as pd
import joblib

from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "email_dataset.csv"
MODEL_PATH = BASE_DIR / "models" / "email_classifier.pkl"


def train_model():

    # Load dataset
    data = pd.read_csv(DATA_PATH)

    # Combine subject and body
    data["text"] = data["subject"] + " " + data["body"]

    X = data["text"]
    y = data["category"]

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    # Create ML pipeline
    model = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("classifier", MultinomialNB())
    ])

    # Train model
    model.fit(X_train, y_train)

    # Evaluate model
    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("Model Training Completed!")
    print("Accuracy:", round(accuracy * 100, 2), "%")

    print("\nClassification Report:")
    print(classification_report(y_test, predictions, zero_division=0))

    # Save trained model
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    print("\nModel saved successfully!")


def predict_email(subject, body):

    model = joblib.load(MODEL_PATH)

    email_text = subject + " " + body

    prediction = model.predict([email_text])

    return prediction[0]


if __name__ == "__main__":
    train_model()
