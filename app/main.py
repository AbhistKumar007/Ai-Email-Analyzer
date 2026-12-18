
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.email_parser import parse_email
from app.phishing_detector import detect_phishing
from app.database import init_db, save_email, get_all_emails
from app.ml_model import predict_email


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# FastAPI application
app = FastAPI(
    title="AI Email Manager",
    description="AI Email Classification and Phishing Detection",
    version="1.0.0"
)

# Static files configuration
app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

# HTML templates configuration
templates = Jinja2Templates(
    directory=BASE_DIR / "templates"
)

# Initialize database
init_db()


# Dashboard homepage
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


# Get all analyzed emails
@app.get("/emails")
def get_emails():
    return get_all_emails()


# Analyze an email
@app.post("/analyze")
def analyze_email(email: dict):

    parsed_email = parse_email(email)

    category = predict_email(
        parsed_email["subject"],
        parsed_email["body"]
    )

    phishing_result = detect_phishing(parsed_email)

    save_email(
        parsed_email,
        category,
        phishing_result
    )

    return {
        "message": "Email analyzed successfully!",
        "email": parsed_email,
        "category": category,
        "phishing_analysis": phishing_result
    }
