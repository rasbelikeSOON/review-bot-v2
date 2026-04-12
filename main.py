import hashlib
import hmac
import json

from fastapi import FastAPI, Request, HTTPException, BackgroundTasks
from config import GITHUB_WEBHOOK_SECRET
from diff import process_diff
from reviewer import review_all
from github_client import post_comment, post_review, set_commit_status

app = FastAPI()

def verify_signature(payload: bytes, signature: str) -> bool:
    expected = "sha256=" + hmac.new(
        GITHUB_WEBHOOK_SECRET.encode(), payload, hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(expected, signature)

async def handle_pr(payload: dict):
    pr = payload["pull_request"]
    repo = payload["repository"]

    owner = repo["owner"]["login"]
    repo_name = repo["name"]
    pr_number = pr["number"]
    diff_url = pr["diff_url"]
    sha = pr["head"]["sha"]

    post_comment(owner, repo_name, pr_number, "🤖 AI review in progress...")

    file_diffs = process_diff(diff_url)
    result = review_all(file_diffs)

    post_review(owner, repo_name, pr_number, result["body"], result["verdict"])
    set_commit_status(owner, repo_name, sha, result["verdict"])

@app.post("/webhook")
async def webhook(request: Request, background_tasks: BackgroundTasks):
    payload_bytes = await request.body()

    sig = request.headers.get("X-Hub-Signature-256", "")
    if not verify_signature(payload_bytes, sig):
        raise HTTPException(status_code=401, detail="Invalid signature")

    event = request.headers.get("X-GitHub-Event")
    payload = json.loads(payload_bytes)

    if event == "pull_request" and payload["action"] in ("opened", "synchronize"):
        background_tasks.add_task(handle_pr, payload)

    return {"status": "ok"}

@app.get("/health")
def health():
    return {"status": "running"}