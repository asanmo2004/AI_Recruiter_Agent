# AI Recruiter Agent

An **AI-powered multi-agent recruitment system** built with **Google ADK, Gemini, Python, and MongoDB** to automate candidate screening, ranking, and recruitment communication.

The system helps recruiters find candidates for a job, evaluate resumes against job descriptions, apply recruiter-defined score thresholds, and automate shortlist/rejection communication.

## 🚀 Features

* **Candidate Retrieval**

  * Fetch candidates who applied for a specific job.
  * Retrieve candidate and application details from MongoDB.

* **AI Resume Screening**

  * Compare candidate resumes with the job description.
  * Generate a suitability score.
  * Rank candidates based on their resume–job match.

* **Recruiter-Defined Threshold**

  * Recruiter can provide a score threshold directly through chat.
  * Candidates above the threshold can be shortlisted.
  * Candidates below the threshold can be rejected.

* **Automated Communication**

  * Generate personalized shortlist and rejection emails.
  * Send emails using Gmail SMTP.
  * Update candidate application status in MongoDB.

* **Multi-Agent Architecture**

  * Specialized agents handle candidate retrieval, screening, and communication.
  * A root Recruiter Agent orchestrates the complete workflow.

## 🏗️ Architecture

```text
                         Recruiter
                            │
                            ▼
                  ┌──────────────────┐
                  │  Recruiter Agent │
                  │   Root Agent     │
                  └────────┬─────────┘
                           │
             ┌─────────────┼─────────────┐
             │             │             │
             ▼             ▼             ▼
      Candidate Agent  Screening Agent  Communication Agent
             │             │             │
             ▼             ▼             ▼
          MongoDB        Gemini         Gmail SMTP
             │             │             │
             │        Resume vs JD       │
             │             │             │
             │          Score            │
             │             ▼             │
             │        Threshold          │
             │             │             │
             │      ┌──────┴──────┐      │
             │      ▼             ▼      │
             │  Shortlisted     Rejected │
             │      │             │      │
             └──────┴─────────────┴──────┘
                            │
                            ▼
                     MongoDB Status
```

## 🤖 Agents

### 1. Recruiter Agent

The main orchestration agent.

Responsibilities:

* Understand recruiter requests.
* Coordinate the subagents.
* Retrieve candidates.
* Trigger resume screening.
* Apply recruiter-defined thresholds.
* Trigger candidate communication.

### 2. Candidate Agent

Responsible for retrieving recruitment data from MongoDB.

Example:

```text
"Show me all candidates who applied for job 69e792e237c7c72d1ff0fa9f"
```

The agent retrieves relevant candidate/application information.

### 3. Screening Agent

Responsible for AI-powered candidate evaluation.

It compares:

```text
Candidate Resume
       +
Job Description
       ↓
   Gemini Analysis
       ↓
Match Score
       ↓
Candidate Ranking
```

Example:

```text
Asan Mohammed    92
Rahul Sharma     87
John Doe         74
David Smith      61
```

### 4. Communication Agent

Handles candidate communication.

For shortlisted candidates:

```text
Candidate → Shortlist Email → MongoDB: SHORTLISTED
```

For rejected candidates:

```text
Candidate → Rejection Email → MongoDB: REJECTED
```

Email delivery is implemented using **Gmail SMTP**.

## 🔄 Recruitment Workflow

A typical recruiter interaction can look like:

```text
Recruiter:
"Find candidates for Java Developer job 123"

                ↓

Candidate Agent
Fetch applications

                ↓

Recruiter:
"Rank them based on the job description"

                ↓

Screening Agent
Resume ↔ Job Description

                ↓

Candidate Scores

Asan       92
Rahul      87
John       74
David      61

                ↓

Recruiter:
"Use 80 as the threshold"

                ↓

Shortlisted:
Asan
Rahul

Rejected:
John
David

                ↓

Recruiter:
"Send the emails"

                ↓

Communication Agent

                ↓

Gmail SMTP + MongoDB Status Update
```

## 🛠️ Tech Stack

| Technology    | Purpose                             |
| ------------- | ----------------------------------- |
| Python        | Backend / Agent development         |
| Google ADK    | Multi-agent framework               |
| Gemini        | LLM-powered screening and reasoning |
| MongoDB Atlas | Candidate and application data      |
| PyMongo       | MongoDB integration                 |
| Gmail SMTP    | Candidate email communication       |
| Python-dotenv | Environment configuration           |

## 📁 Project Structure

```text
Agent/
│
├── my_agent/
│   ├── __init__.py
│   ├── agent.py
│   ├── db.py
│   │
│   └── subagent/
│       ├── __init__.py
│       ├── candidate_agent.py
│       ├── screening_agent.py
│       └── communication_agent.py
│
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-recruiter-agent.git
cd ai-recruiter-agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install google-adk pymongo python-dotenv
```

If additional dependencies are used by your screening implementation, install them as well.

### 4. Configure environment variables

Create a `.env` file:

```env
MONGO_URI=your_mongodb_connection_string

SMTP_HOST=smtp.gmail.com
SMTP_PORT=465
SMTP_EMAIL=your_email@gmail.com
SMTP_PASSWORD=your_gmail_app_password
```

### 5. Run the ADK application

```bash
adk web
```

Then open the local ADK development interface shown in the terminal.

## 🔐 Security

Never commit sensitive credentials to GitHub.

The following files should remain private:

```text
.env
credentials.json
token.json
```

Use `.env.example` for sharing the required configuration structure:

```env
MONGO_URI=your_mongodb_connection_string
SMTP_HOST=smtp.gmail.com
SMTP_PORT=465
SMTP_EMAIL=your_email@gmail.com
SMTP_PASSWORD=your_gmail_app_password
```

For Gmail SMTP authentication, use an **App Password** rather than your normal Gmail account password.

## 🎯 Future Enhancements

* Resume PDF parsing and automatic text extraction.
* Semantic resume–JD matching using embeddings.
* Candidate skill extraction.
* Interview scheduling.
* Calendar integration.
* Recruiter dashboard.
* Candidate feedback generation.
* Interview question generation.
* Email templates configurable by recruiters.
* Bulk candidate screening.
* Recruitment analytics and reporting.
* Human approval workflow before sending emails.

## 📌 Example Use Cases

### Candidate Search

```text
"Show me candidates who applied for job 123."
```

### Candidate Ranking

```text
"Rank these candidates based on the job description."
```

### Threshold-Based Screening

```text
"Shortlist candidates with a score above 80."
```

### Candidate Communication

```text
"Send shortlist emails to the selected candidates."
```

### Recruitment Automation

```text
"Find candidates for the Java Developer role,
rank them against the JD,
use 80 as the threshold,
and prepare the shortlist and rejection list."
```

## 👨‍💻 Project Goal

The goal of this project is to demonstrate how **AI agents can automate repetitive recruitment tasks** while keeping the recruiter in control of important decisions such as screening thresholds and candidate communication.

---

**Built with Python • Google ADK • Gemini • MongoDB • Gmail SMTP**
