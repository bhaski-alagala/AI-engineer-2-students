"""Projects 1-5. Each one is an instruction (prompt) plus your text."""
PROJECTS = {
    "1": ("Hello AI chat", "Answer simply, in under 100 words."),
    "2": ("Story maker", "Write a kind 150-word children's story from these ideas."),
    "3": ("Quiz generator", "Write 5 multiple-choice questions on this topic. Put all answers at the end."),
    "4": ("Translator buddy", "Translate into the language named on the first line. Return only the translation."),
    "5": ("Email drafter", "Draft a short polite email from these points. Do not invent facts."),
}

def run(number, text, ai):
    if number not in PROJECTS:
        raise ValueError("Choose a project from 1 to 5")
    if not 0 < len(text.strip()) <= 4000:
        raise ValueError("Type between 1 and 4000 characters")
    return ai.chat([{"role": "system", "content": PROJECTS[number][1]},
                    {"role": "user", "content": text}])
