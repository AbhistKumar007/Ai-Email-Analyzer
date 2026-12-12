
import re
from urllib.parse import urlparse
from ipaddress import ip_address


def detect_phishing(email):

    subject = email.get("subject", "").lower()
    body = email.get("body", "").lower()

    text = subject + " " + body

    score = 0
    reasons = []

    # Suspicious words and phrases
    suspicious_keywords = [
        "verify your password",
        "account suspended",
        "account blocked",
        "click immediately",
        "urgent action required",
        "confirm your identity",
        "share your otp",
        "claim your reward"
    ]

    for keyword in suspicious_keywords:
        if keyword in text:
            score += 15
            reasons.append("Suspicious phrase: " + keyword)

    # Extract URLs
    url_pattern = r"https?://[^\s<>\"']+"
    links = re.findall(url_pattern, email.get("body", ""))

    # Check URLs
    for link in links:

        try:
            parsed = urlparse(link)
            domain = parsed.hostname

            if not domain:
                continue

            # Check IP address instead of domain
            try:
                ip_address(domain)
                score += 25
                reasons.append("URL uses an IP address")
            except ValueError:
                pass

            # Check URL shorteners
            shorteners = [
                "bit.ly",
                "tinyurl.com",
                "t.co",
                "is.gd"
            ]

            if domain.lower() in shorteners:
                score += 20
                reasons.append("URL uses a link shortener")

            # Check insecure HTTP
            if parsed.scheme == "http":
                score += 10
                reasons.append("URL uses insecure HTTP")

            # Check punycode domain
            if "xn--" in domain.lower():
                score += 25
                reasons.append("URL contains a punycode domain")

        except Exception:
            reasons.append("Unable to analyse a URL")

    # Keep score between 0 and 100
    score = min(score, 100)

    # Determine risk level
    if score >= 50:
        risk_level = "High"
    elif score >= 20:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "risk_score": score,
        "risk_level": risk_level,
        "reasons": reasons,
        "links_found": links
    }
