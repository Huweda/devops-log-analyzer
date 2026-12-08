
# DevOps Log Analyzer

A Python-based log analysis tool that helps identify application errors, warnings, and recurring issues from log files.

## Features

- Reads application log files.
- Categorizes INFO, WARNING, and ERROR messages.
- Counts log entries by severity.
- Identifies frequently occurring errors.
- Generates a text-based analysis report.
- Handles missing and empty log files.
- Includes automated tests using pytest.

## Project Structure

devops-log-analyzer/
├── logs/
│   └── application.log
├── reports/
├── log_analyzer.py
├── test_log_analyzer.py
├── requirements.txt
├── README.md
└── .gitignore

## Technologies Used

- Python 3
- Linux / WSL
- Git and GitHub
- pytest

## Setup and Execution

### 1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Navigate into the project

cd devops-log-analyzer

### 3. Create a virtual environment

python3 -m venv .venv

### 4. Activate the environment

source .venv/bin/activate

### 5. Install dependencies

pip install -r requirements.txt

### 6. Run the analyzer

python3 log_analyzer.py

### 7. Run automated tests

pytest -v

## Sample Output

===== LOG ANALYSIS REPORT =====
Total INFO messages: 6
Total WARNING messages: 3
Total ERROR messages: 5

===== TOP ERRORS =====
Database connection timeout: 2 occurrence(s)
Payment service unavailable: 2 occurrence(s)
Failed to process user request: 1 occurrence(s)

## Future Enhancements

- Add support for multiple log files.
- Generate JSON reports.
- Add automated CI testing using GitHub Actions.
- Explore AI-assisted log analysis.
