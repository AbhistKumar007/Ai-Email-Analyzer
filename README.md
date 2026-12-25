
# 📧 AI Email Manager – Intelligent Email Automation System

An AI-powered email management system built with Python and FastAPI that connects to Gmail, analyzes incoming emails, detects potential phishing and spam messages, and automatically classifies emails into meaningful categories.

The goal is to make email management smarter, faster, and more secure through automation and machine learning.

## 🚀 Project Overview

Managing hundreds of emails manually can be time-consuming. AI Email Manager aims to simplify this process by integrating Gmail API, Machine Learning, and a centralized dashboard.

The application fetches emails from a connected Gmail account, analyzes their content, identifies potential threats, and organizes them into different categories.

## ✨ Key Features

- **Gmail Integration:** Secure Gmail authentication using OAuth 2.0.
- **Email Fetching:** Retrieve email data using the official Gmail API.
- **Spam Detection:** Identify unwanted and suspicious emails.
- **Phishing Detection:** Analyze emails for potentially malicious content.
- **Email Classification:** Categorize emails into Important, Personal, Promotions, and Spam.
- **Dashboard:** View and manage email statistics through a centralized interface.
- **Database Management:** Store and organize email records.
- **Automated Processing:** Schedule background tasks for email management.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API development |
| Uvicorn | ASGI server |
| Gmail API | Gmail integration |
| OAuth 2.0 | Secure authentication |
| Pandas | Email data processing |
| Scikit-learn | Machine Learning |
| SQLAlchemy | Database management |
| SQLite | Data storage |
| APScheduler | Background task scheduling |
| HTML, CSS, JavaScript | Frontend development |
| Chart.js | Dashboard visualizations |

## 📂 Project Structure

```text
AI-Email-Manager/
│
├── app/
│   ├── main.py
│   ├── gmail_auth.py
│   ├── email_parser.py
│   ├── phishing_detector.py
│   ├── ml_model.py
│   ├── classifier.py
│   └── database.py
│
├── data/
├── models/
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   ├──html/
├── tests/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md

```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AbhistKumar007/Ai-Email-Analyzer.git
```

### 2. Navigate to the Project

```bash
cd Ai-Email-Analyzer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gmail API

1. Open [Google Cloud Console](https://console.cloud.google.com/).
2. Create a Google Cloud project.
3. Enable the Gmail API.
4. Configure the OAuth consent screen.
5. Create OAuth 2.0 Client ID credentials.
6. Download the OAuth credentials JSON file.
7. Save it as `credentials.json` in the project root.

The application uses the following Gmail permission:

```python
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
```

### 6. Run the Application

```bash
uvicorn app.main:app --reload
```

Open your browser:

```text
http://127.0.0.1:8000
```

## 🔐 Security

- OAuth 2.0 authentication for Gmail access.
- Gmail read-only permission by default.
- Sensitive credentials should never be committed to GitHub.
- Environment variables are used for configuration.
- Authentication tokens must be stored securely.

Add the following to `.gitignore`:

```gitignore
venv/
__pycache__/
.env
credentials.json
token.json
*.db
```

## 🧠 How It Works

1. User connects their Gmail account through Google OAuth 2.0.
2. Gmail API retrieves authorized email data.
3. Email parser extracts relevant information.
4. Machine Learning analyzes and classifies emails.
5. Phishing detection checks suspicious email characteristics.
6. SQLAlchemy stores processed email records.
7. Dashboard displays email categories, statistics, and insights.

## 📈 Future Improvements

- [ ] Advanced AI-based email classification.
- [ ] Real-time Gmail synchronization.
- [ ] Improved phishing detection.
- [ ] Smart email prioritization.
- [ ] Automated email labeling.
- [ ] Multi-user Gmail authentication.
- [ ] Email summarization using AI.
- [ ] Advanced analytics and reporting.
- [ ] Cloud deployment.

## 🎯 Project Goals

The primary objective is to develop an intelligent email management platform that reduces manual inbox management, improves email organization, and helps users identify potentially harmful emails.

## 👨‍💻 Developer

**Abhist Kumar**

B.Tech – Computer Science & Engineering (Cyber Security)

GitHub: [@AbhistKumar007](https://github.com/AbhistKumar007)

---

⭐ If you find this project interesting, consider giving it a star!

*Built with Python, Machine Learning, and a passion for Cybersecurity.*
