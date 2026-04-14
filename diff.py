import requests
from config import GITHUB_TOKEN

HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3.diff"
}

EXCLUDED_FILES = [
    "package-lock.json",
    "yarn.lock",
    "poetry.lock",
    ".github/",
    ".env",
]

def fetch_diff(diff_url: str) -> str:
    response = requests.get(diff_url, headers=HEADERS)
    response.raise_for_status()
    return response.text

def clean_diff(raw_diff: str) -> str:
    chunks = raw_diff.split("diff --git")
    cleaned = []

    for chunk in chunks:
        if not chunk.strip():
            continue
        if any(excluded in chunk for excluded in EXCLUDED_FILES):
            continue
        cleaned.append("diff --git" + chunk)

    return "\n".join(cleaned)

def split_by_file(diff: str) -> list[str]:
    chunks = diff.split("diff --git")
    return ["diff --git" + c for c in chunks if c.strip()]

def process_diff(diff_url: str) -> list[str]:
    raw = fetch_diff(diff_url)
    cleaned = clean_diff(raw)
    return split_by_file(cleaned)