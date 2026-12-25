# Jira-WIth-Python

Automate Jira Cloud from Python using the Jira REST API v3 - list issues in a project and create new Task issues from the command line.

## Files

- `jira_client.py` - JiraClient class (list/create issues) + CLI
- `requirements.txt` - Python dependencies (`requests`)
- `.env.example` - environment variables template

## Setup

```bash
pip install -r requirements.txt
export JIRA_BASE_URL="https://your-domain.atlassian.net"
export JIRA_EMAIL="you@example.com"
export JIRA_API_TOKEN="your-api-token"   # create at id.atlassian.com
```

Never commit your API token - `.env` is gitignored.

## Usage

```bash
# List recent issues in a project
python jira_client.py list SCRUM

# Create a new Task issue
python jira_client.py create SCRUM "Fix login bug" "Steps to reproduce..."
```

## Tech

- Python 3
- Jira Cloud REST API v3
- requests
