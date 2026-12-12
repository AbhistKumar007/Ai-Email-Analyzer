
from fastapi import FastAPI
from app.email_parser import parse_email
from app.classifier import classify_email
from app.phishing_detector import detect_phishing
from app.database import init_db, save_email, get_all_emails
from app.ml_model import predict_email
app = FastAPI(
    title="AI Email Manager",
    description="Backend API for email classification and phishing detection",
    version="1.0.0"
)

# Initialize database
init_db()


@app.get("/")
def home():
    return {
        "message": "AI Email Manager API is running!"
    }


@app.get("/emails")
def get_emails():
    return get_all_emails()


@app.post("/analyze")
def analyze_email(email: dict):
   #parse email
    parsed_email = parse_email(email)
#predict category using ml
    category = predict_email(
        parsed_email["subject"],
        parsed_email["body"]
    )
#detect phishing
    phishing_result = detect_phishing(parsed_email)
# save email in database
    save_email(parsed_email, category, phishing_result)


# return response
    return {
        "message": "Email analyzed and saved successfully!",
        "email": parsed_email,
        "category": category,
        "phishing_analysis": phishing_result
    }
