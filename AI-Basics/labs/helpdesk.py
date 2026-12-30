"""Lab 20: answers from class PDFs, keeps a log, teacher approves FAQs."""
import datetime, json, pathlib
from tinyai import TinyAI
from ask_pdf import answer

HERE = pathlib.Path(__file__).parent

def save(file, record):
    with open(HERE / file, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")

def ask(question, ai):
    reply = answer(question, ai)
    save("helpdesk_log.jsonl", {"time": datetime.datetime.now().isoformat(), "q": question, "a": reply})
    return reply

if __name__ == "__main__":
    ai = TinyAI()
    while q := input("Question (empty to stop): "):
        a = ask(q, ai)
        print(a)
        if input("Teacher: approve for FAQ? [y/n] ") == "y":
            save("faq.jsonl", {"q": q, "a": a})
