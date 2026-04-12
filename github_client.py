import requests
from config import GITHUB_TOKEN

HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}

def post_comment(owner: str, repo: str, pr_number: int, body: str):
    url = f"https://api.github.com/repos/{owner}/{repo}/issues/{pr_number}/comments"
    requests.post(url, json={"body": body}, headers=HEADERS)

def post_review(owner: str, repo: str, pr_number: int, body: str, verdict: str):
    url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pr_number}/reviews"
    event = "REQUEST_CHANGES" if verdict == "REQUEST_CHANGES" else "APPROVE"
    requests.post(url, json={"body": body, "event": event}, headers=HEADERS)

def set_commit_status(owner: str, repo: str, sha: str, verdict: str):
    url = f"https://api.github.com/repos/{owner}/{repo}/statuses/{sha}"
    state = "failure" if verdict == "REQUEST_CHANGES" else "success"
    payload = {
        "state": state,
        "description": "AI Review complete" if state == "success" else "Issues found — review required",
        "context": "pr-review-bot"
    }
    requests.post(url, json=payload, headers=HEADERS)