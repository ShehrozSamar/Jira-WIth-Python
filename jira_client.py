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

REQUIRED_ENV_VARS = ("JIRA_BASE_URL", "JIRA_EMAIL", "JIRA_API_TOKEN")


class JiraClient:
    def __init__(self):
        missing = [name for name in REQUIRED_ENV_VARS if not os.environ.get(name)]
        if missing:
            raise RuntimeError(
                "Missing required environment variable(s): "
                + ", ".join(missing)
                + ". See .env.example for the expected variables."
            )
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
                    "content": [
                        {
                            "type": "paragraph",
                            "content": [{"type": "text", "text": description}],
                        }
                    ],
                },
            }
        }
        response = requests.post(url, headers=self.headers, auth=self.auth, json=payload, timeout=30)
        response.raise_for_status()
        return response.json()["key"]


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return
    try:
        client = JiraClient()
    except RuntimeError as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
    command, project_key = sys.argv[1], sys.argv[2]
    if command == "list":
        for issue in client.list_issues(project_key):
            print(issue["key"], issue["fields"]["summary"])
    elif command == "create" and len(sys.argv) >= 4:
        description = sys.argv[4] if len(sys.argv) > 4 else ""
        print("Created", client.create_issue(project_key, sys.argv[3], description))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
