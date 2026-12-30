"""Lab 18: a writer agent and a checker agent share your notes."""
import pathlib
from tinyai import TinyAI

def research(question, notes, ai):
    base = f"NOTES:\n{notes}\nQUESTION: {question}\n"
    draft = ai.ask(base + "Answer only from the notes and cite file names.")
    check = ai.ask(base + f"DRAFT: {draft}\nList unsupported claims, or say PASS.")
    return draft, check

if __name__ == "__main__":
    notes = "\n".join(f"[{f.name}] {f.read_text(encoding='utf-8')[:3000]}"
                      for f in pathlib.Path("sources").glob("*.txt"))
    if not notes:
        raise SystemExit("Put .txt notes in the sources folder.")
    draft, check = research(input("Question: "), notes, TinyAI())
    print("WRITER:\n" + draft, "\n\nCHECKER:\n" + check)
