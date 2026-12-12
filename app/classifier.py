
def classify_email(email):

    # Get email details
    subject = email.get("subject", "").lower()
    body = email.get("body", "").lower()

    # Combine subject and body
    text = subject + " " + body

    # Spam keywords
    spam_keywords = [
        "you won", "free money", "lottery",
        "claim your prize", "earn money",
        "congratulations"
    ]

    # Promotions keywords
    promotion_keywords = [
        "discount", "offer", "sale",
        "limited time", "coupon",
        "buy now", "special offer"
    ]

    # Important keywords
    important_keywords = [
        "urgent", "deadline", "important",
        "assignment", "meeting",
        "exam", "interview"
    ]

    # Check Spam
    if any(word in text for word in spam_keywords):
        return "Spam"

    # Check Promotions
    elif any(word in text for word in promotion_keywords):
        return "Promotions"

    # Check Important
    elif any(word in text for word in important_keywords):
        return "Important"

    # Default category
    else:
        return "Personal"
