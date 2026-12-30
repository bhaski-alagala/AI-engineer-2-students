"""Type a reminder in plain English; your phone and laptop get it."""
import json, os, urllib.request
from tinyai import TinyAI

def understand(text, ai):
    reply = ai.ask('Return only JSON like {"minutes": 30, "task": "drink water"}. '
                   "minutes is how long from now. Request: " + text)
    data = json.loads(reply[reply.find("{"):reply.rfind("}") + 1])
    minutes, task = int(data["minutes"]), str(data["task"]).strip()
    if not (1 <= minutes <= 4320 and task):
        raise ValueError("Use a time from 1 minute to 3 days")
    return minutes, task

def send(minutes, task):
    base = os.environ.get("NTFY_URL", "https://ntfy.sh")
    req = urllib.request.Request(f"{base}/{os.environ['NTFY_TOPIC']}",
                                 task.encode(), {"In": f"{minutes}m"})
    urllib.request.urlopen(req, timeout=30).close()

if __name__ == "__main__":
    minutes, task = understand(input("Remind me: "), TinyAI())
    if input(f"'{task}' in {minutes} minutes. OK? [y/n] ").lower() == "y":
        send(minutes, task)
        print("Scheduled.")
