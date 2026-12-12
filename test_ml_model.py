
from app.ml_model import predict_email

subject = "Your assignment deadline is tomorrow"

body = "Please submit your cybersecurity assignment before 5 PM."

result = predict_email(subject, body)

print("Predicted Email Category:", result)
