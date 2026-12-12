
import re
from html import unescape


def parse_email(email):

    sender = email.get("sender", "Unknown")
    subject = email.get("subject", "No Subject")
    body = email.get("body", "")
    date = email.get("date", "Unknown")

    body = unescape(body)

    url_pattern = r"https?://[^\s<>\"']+"
    links = re.findall(url_pattern, body)

    word_count = len(body.split())

    parsed_data = {
        "sender": sender,
        "subject": subject,
        "body": body,
        "date": date,
        "links": links,
        "word_count": word_count
    }

    return parsed_data
