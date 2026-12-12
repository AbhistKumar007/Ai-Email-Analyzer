
from app.classifier import classify_email


# Sample emails
emails = [
    {
        "subject": "Congratulations! You won a prize",
        "body": "Claim your prize now. You won free money!"
    },
    {
        "subject": "Special discount offer",
        "body": "Get 50% discount. Limited time sale!"
    },
    {
        "subject": "Assignment submission deadline",
        "body": "Submit your important assignment tomorrow."
    },
    {
        "subject": "Hello friend",
        "body": "How are you? Let's meet soon."
    }
]


# Test classifier
print("AI EMAIL CLASSIFIER")
print("========================")

for email in emails:

    category = classify_email(email)

    print("\nSubject:", email["subject"])
    print("Category:", category)

print("\nClassification completed!")
