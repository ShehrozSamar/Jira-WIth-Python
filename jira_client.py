"""Small Jira Cloud REST API client.

Credentials are read from environment variables - never hardcode them:
  JIRA_BASE_URL   e.g. https://your-domain.atlassian.net
  JIRA_EMAIL      your Atlassian account email
  JIRA_API_TOKEN  API token from id.atlassian.com

Usage:
  python jira_client.py list PROJECTKEY
  python jira_client.py create PROJECTKEY "Issue summary" "Issue description"
"""
import os
import sys

import requests
from requests.auth import HTTPBasicAuth


class JiraClient:
    def __init__(self):
        self.base_url = os.environ["JIRA_BASE_URL"].rstrip("/")
        self.auth = HTTPBasicAuth(os.environ["JIRA_EMAIL"], os.environ["JIRA_API_TOKEN"])
        self.headers = {"Accept": "application/json", "Content-Type": "application/json"}

    def list_issues(self, project_key, max_results=20):
        """Return recent issues in a project using JQL search."""
        url = f"{self.base_url}/rest/api/3/search"
        params = {"jql": f"project = {project_key} ORDER BY created DESC", "maxResults": max_results}
        response = requests.get(url, headers=self.headers, auth=self.auth, params=params, timeout=30)
        response.raise_for_status()
        return response.json().get("issues", [])

    def create_issue(self, project_key, summary, description=""):
        """Create a Task issue and return its key."""
        url = f"{self.base_url}/rest/api/3/issue"
        payload = {
            "fields": {
                "project": {"key": project_key},
                "summary": summary,
                "issuetype": {"name": "Task"},
                "description": {
                    "type": "doc",
                    "version": 1,
                    "content": [{"type": "paragraph", "content": [{"type": "text", "text": description or summary}]} ],
                },
            }
        }
        response = requests.post(url, headers=self.headers, auth=self.auth, json=payload, timeout=30)
        response.raise_for_status()
        return response.json()["key"]


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 1
    client = JiraClient()
    command, project = sys.argv[1], sys.argv[2]
    if command == "list":
        for issue in client.list_issues(project):
            fields = issue["fields"]
            print(f"{issue['key']}: {fields['summary']} [{fields['status']['name']}]")
    elif command == "create":
        summary = sys.argv[3] if len(sys.argv) > 3 else "New task from Python"
        description = sys.argv[4] if len(sys.argv) > 4 else ""
        print("Created", client.create_issue(project, summary, description))
    else:
        print(f"Unknown command: {command}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
