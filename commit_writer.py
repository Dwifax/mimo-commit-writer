#!/usr/bin/env python3
"""MiMo Commit Writer - AI git commit messages."""
import os, subprocess
from openai import OpenAI

client = OpenAI(api_key=os.getenv("MIMO_API_KEY"), base_url="https://api.xiaomimimo.com/v1")

def generate():
    diff = subprocess.check_output(["git", "diff", "--cached"], text=True)
    if not diff.strip(): print("No staged changes."); return
    r = client.chat.completions.create(model="mimo-v2.5", messages=[
        {"role": "system", "content": "Conventional Commits. Max 72 chars."},
        {"role": "user", "content": f"Diff:\n{diff[:6000]}"}], max_tokens=100)
    msg = r.choices[0].message.content.strip()
    print(f"Suggested: {msg}")
    if input("Use? (y/n): ").lower() == "y": subprocess.run(["git", "commit", "-m", msg])

if __name__ == "__main__": generate()
