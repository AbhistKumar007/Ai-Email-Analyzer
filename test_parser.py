
from app.email_parser import parse_email


# Sample email
sample_email = {
    "sender": "security@example.com",
    "subject": "Important Account Alert",
    "body": "Your account is blocked. Visit https://example.com to verify your account.",
    "date": "08 December 2026"
}


# Parse the email
result = parse_email(sample_email)


# Display results
print("EMAIL ANALYSIS")
print("----------------------")

print("Sender:", result["sender"])
print("Subject:", result["subject"])
print("Body:", result["body"])
print("Date:", result["date"])
print("Links:", result["links"])
print("Word Count:", result["word_count"])
