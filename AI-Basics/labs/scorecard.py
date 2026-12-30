"""Lab 19: 20 questions, each with a word the answer must contain."""
import re
from tinyai import TinyAI

CASES = """2+2?=4|Capital of India?=Delhi|Command to list files in Linux?=ls
Command to show disk space?=df|Command to show current folder?=pwd|Full form of CPU?=central
Full form of RAM?=random|Full form of MCP in AI?=protocol|Full form of RAG?=retrieval
Full form of LLM?=language|Default SSH port?=22|Default HTTPS port?=443|10*12?=120
Command to change file permissions?=chmod|Command to change file owner?=chown
Command to list processes?=ps|Days in a week?=7|Opposite of hot?=cold
Version control tool made by Linus Torvalds?=git|Tool to schedule jobs in Unix?=cron"""

def score(ai):
    cases = [c.split("=") for c in re.split(r"[|\n]", CASES)]
    passed = 0
    for q, want in cases:
        got = ai.ask(q + " Answer briefly.")
        ok = bool(re.search(rf"\b{re.escape(want)}\b", got, re.I))
        passed += ok
        print("PASS" if ok else "FAIL", q)
    return passed, len(cases)

if __name__ == "__main__":
    print("Score: %d/%d" % score(TinyAI()))
