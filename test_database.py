
from app.database import init_db, save_email, get_all_emails
from app.classifier import classify_email
from app.phishing_detector import detect_phishing
from app.email_parser import parse_email


# Sample email
sample_email = {
    "sender": "security@example.com",
    "subject": "Urgent account verification",
    "body": "Your account is blocked. Verify your password at http://192.168.1.10/login",
    "date": "10 December 2026"
}


# Step 1: Parse email
parsed_email = parse_email(sample_email)


# Step 2: Classify email
category = classify_email(parsed_email)


# Step 3: Detect phishing
phishing_result = detect_phishing(parsed_email)


# Step 4: Initialize database
init_db()


# Step 5: Save email
save_email(parsed_email, category, phishing_result)


# Step 6: Retrieve saved emails
saved_emails = get_all_emails()


print("\nSAVED EMAIL RECORDS")
print("========================")

for email in saved_emails:

    print("\nID:", email["id"])
    print("Sender:", email["sender"])
    print("Subject:", email["subject"])
    print("Category:", email["category"])
    print("Risk Score:", email["risk_score"])
    print("Risk Level:", email["risk_level"])

print("\nDatabase testing completed!")
