"""Lab 6: a tiny Naive Bayes spam sorter. No LLM needed."""
import math, re
from collections import Counter

TRAIN = [("spam", "win a free prize now"), ("spam", "urgent claim your cash reward"),
         ("spam", "free offer click this link"), ("spam", "you won money send your otp"),
         ("ok", "class starts at ten tomorrow"), ("ok", "backup job finished on server"),
         ("ok", "can you send the meeting notes"), ("ok", "mom called please call back")]
words = lambda s: re.findall(r"[a-z]+", s.lower())
counts = {k: Counter(w for l, s in TRAIN if l == k for w in words(s)) for k in ("spam", "ok")}
vocab = set(counts["spam"]) | set(counts["ok"])

def classify(text):
    known = [w for w in words(text) if w in vocab]
    if not known:
        return "not sure"
    score = {k: sum(math.log((c[w] + 1) / (sum(c.values()) + len(vocab))) for w in known)
             for k, c in counts.items()}
    return max(score, key=score.get)

if __name__ == "__main__":
    print(classify(input("Message: ")))
