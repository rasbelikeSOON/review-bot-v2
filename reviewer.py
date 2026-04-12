from groq import Groq
from config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = """You are a senior code reviewer. Review this diff and identify:
1. 🔴 BLOCKING — bugs, security risks, breaking changes
2. 🟡 WARNINGS — performance issues, missing error handling
3. 🟢 SUGGESTIONS — minor improvements

Be concise and specific. Only comment on real issues.
End with either APPROVE or REQUEST_CHANGES."""

def review_file(file_diff: str) -> str:
    try:
        if len(file_diff) > 12000:
            file_diff = file_diff[:12000] + "\n... [truncated]"

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": file_diff}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Groq error: {e}")
        return f"⚠️ Review failed: {str(e)}"

def review_all(file_diffs: list[str]) -> dict:
    results = []
    verdict = "APPROVE"

    try:
        for diff in file_diffs:
            review = review_file(diff)
            results.append(review)
            if "REQUEST_CHANGES" in review:
                verdict = "REQUEST_CHANGES"
    except Exception as e:
        print(f"review_all error: {e}")
        results.append(f"⚠️ Review failed: {str(e)}")

    return {
        "body": "\n\n---\n\n".join(results),
        "verdict": verdict
    }