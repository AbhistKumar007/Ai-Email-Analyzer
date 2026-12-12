
from app.phishing_detector import detect_phishing


emails = [

    {
        "subject": "Urgent account verification",
        "body": "Your account is suspended. Verify your password immediately at http://192.168.1.10/login"
    },

    {
        "subject": "Congratulations!",
        "body": "You received a special gift. Visit https://example.com"
    },

    {
        "subject": "College assignment",
        "body": "Please submit your assignment before tomorrow."
    }

]


print("AI PHISHING DETECTOR")
print("========================")

for email in emails:

    result = detect_phishing(email)

    print("\nSubject:", email["subject"])
    print("Risk Score:", result["risk_score"])
    print("Risk Level:", result["risk_level"])
    print("Reasons:", result["reasons"])
    print("Links:", result["links_found"])

print("\nPhishing analysis completed!")
