# Jira-WIth-Python

Practice project for automating Jira with Python (Jira REST API / `jira` library).

## Planned examples

- Create and update Jira issues from Python
- Search issues with JQL
- Add comments and transitions

## Setup

```bash
pip install jira
```

Configure your Jira site URL, email, and API token via environment variables — never commit tokens or passwords to this repository:

```bash
export JIRA_URL="https://your-domain.atlassian.net"
export JIRA_EMAIL="you@example.com"
export JIRA_API_TOKEN="your-api-token"
```

## Tech

- Python 3
- Jira REST API
