
from app.gmail_client import connect_gmail

if __name__ == "__main__":
    service = connect_gmail()

    profile = service.users().getProfile(
        userId="me"
    ).execute()

    print("Connected Gmail:", profile["emailAddress"])
    print("Total messages:", profile["messagesTotal"])
